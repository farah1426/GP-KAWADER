"""Kawader: local Qwen embeddings, Qdrant search, and local reranking.
Run: python -m streamlit run app.py
Qwen runs locally. Save operations send vectors and metadata to Qdrant.
"""
import os
import time
import hashlib
from datetime import datetime, timezone
from urllib.parse import urlparse
from uuid import NAMESPACE_URL, uuid5, uuid4
import numpy as np
import streamlit as st

os.environ.setdefault('HF_HUB_DISABLE_SYMLINKS_WARNING', '1')
MODEL_NAME = 'Qwen/Qwen3-Embedding-0.6B'
RERANKER_NAME = 'Qwen/Qwen3-Reranker-0.6B'
RERANK_MAX_TOKENS = 4096
RERANK_TASK = (
    "Evaluate how well the candidate's resume matches the job description. "
    "Compare the candidate's demonstrated skills, relevant work experience, "
    "education, certifications, and responsibilities with the job requirements. "
    "Give greatest importance to explicitly stated mandatory requirements, "
    "but also consider relevant preferred qualifications and transferable skills. "
    "Use concrete evidence from anywhere in the resume; do not rely only on "
    "matching keywords or section headings. Distinguish between a requirement "
    "that the resume clearly shows is unmet and information that is simply not "
    "mentioned. Do not assume that an unmentioned qualification is absent. "
    "Assess the overall relevance of the resume to this specific job, and answer "
    "yes when there is meaningful evidence of a relevant match."
)
RERANK_LIMIT = 20
SEARCH_PAGE_SIZE = 50
JOB_SCOPE_FIELD = 'kawader_job_scope'
EXPECTED_DIM = 1024
MAX_SEQ_LENGTH = 4096
DEFAULT_TASK = 'Given a job description, retrieve CVs of candidates who match the job requirements'


st.set_page_config(page_title='Kawader - Embedding Experiment', layout='wide')

@st.cache_resource(show_spinner=False)
def load_model():
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(MODEL_NAME)
    model.max_seq_length = MAX_SEQ_LENGTH
    if model.get_sentence_embedding_dimension() != EXPECTED_DIM:
        raise RuntimeError('Expected 1024 dimensions. Check the model configuration.')
    return model

@st.cache_resource(show_spinner=False)
def load_reranker():
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    tokenizer = AutoTokenizer.from_pretrained(RERANKER_NAME)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    dtype = torch.float16 if device.type == "cuda" else torch.float32
    model = AutoModelForCausalLM.from_pretrained(RERANKER_NAME, torch_dtype=dtype)
    return tokenizer, model.to(device).eval(), device


def rerank(job_text, candidates):
    import torch

    tokenizer, model, device = load_reranker()
    prefix = (
        "<|im_start|>system\n"
        "Judge whether the document is relevant to the query based on the instruction. "
        "Answer only yes or no.<|im_end|>\n"
        "<|im_start|>user\n"
        f"<Instruct>: {RERANK_TASK}\n<Query>: {job_text}\n<Document>: "
    )
    suffix = "<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n"
    prefix_ids = tokenizer.encode(prefix, add_special_tokens=False)
    suffix_ids = tokenizer.encode(suffix, add_special_tokens=False)
    cv_token_limit = RERANK_MAX_TOKENS - len(prefix_ids) - len(suffix_ids)
    if cv_token_limit < 128:
        raise ValueError("The job description is too long for reranking.")

    answer_ids = tokenizer.convert_tokens_to_ids(["no", "yes"])
    rows = []
    truncated_ids = []
    with torch.inference_mode():
        for hit, text in candidates:
            cv_ids = tokenizer.encode(text, add_special_tokens=False)
            if len(cv_ids) > cv_token_limit:
                truncated_ids.append(hit["cv_id"])
            input_ids = torch.tensor(
                [prefix_ids + cv_ids[:cv_token_limit] + suffix_ids], device=device
            )
            logits = model(input_ids=input_ids, use_cache=False, logits_to_keep=1).logits
            answer_logits = logits[0, -1, answer_ids].float()
            score = answer_logits.softmax(dim=0)[1].item()
            if not np.isfinite(score):
                raise ValueError("The reranker returned an invalid relevance score.")
            rows.append((hit, score))

    # Python's stable sort keeps the original order when scores are equal.
    rows.sort(key=lambda item: item[1], reverse=True)
    return [
        {
            "CV ID": hit["cv_id"],
            "Rank before": hit["rank"],
            "Rank after": rank,
            "Cosine similarity": round(hit["similarity"], 4),
            "Reranker score": round(score, 4),
        }
        for rank, (hit, score) in enumerate(rows, start=1)
    ], truncated_ids

def text_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def vector_matches(actual, expected):
    if isinstance(actual, dict):
        actual = actual.get("")
    if actual is None:
        return False
    actual = np.asarray(actual, dtype=float)
    expected = np.asarray(expected, dtype=float)
    if actual.shape != (EXPECTED_DIM,) or expected.shape != actual.shape:
        return False
    if not np.isfinite(actual).all() or not np.isfinite(expected).all():
        return False
    norm_actual = np.linalg.norm(actual)
    norm_expected = np.linalg.norm(expected)
    if not norm_actual or not norm_expected:
        return False
    return bool(np.allclose(actual / norm_actual, expected / norm_expected, atol=1e-5, rtol=1e-4))


def connect(url, key):
    from qdrant_client import QdrantClient
    parsed = urlparse(url.strip())
    if parsed.scheme != 'https' or not parsed.hostname or parsed.path not in ('', '/') or parsed.query or parsed.fragment or parsed.username:
        raise ValueError('Use the HTTPS Endpoint from Cluster Overview, without /dashboard or other paths.')
    if not key.strip():
        raise ValueError('Enter your API key.')
    return QdrantClient(url=url.strip().rstrip('/'), api_key=key.strip(), timeout=30)

def check_collection(client, name):
    info = client.get_collection(name)
    config = info.config.params.vectors
    if isinstance(config, dict):
        if set(config) != {''}:
            raise ValueError('This collection must have one unnamed vector.')
        config = config['']
    if config.size != EXPECTED_DIM or str(getattr(config.distance, 'value', config.distance)).lower() != 'cosine':
        raise ValueError('Collection must use 1024 dimensions and Cosine.')
    return info

def error_message(error):
    # Do not expose connection details, keys, pasted CVs, or raw response bodies.
    if isinstance(error, ValueError):
        return str(error)
    return f'Operation failed ({type(error).__name__}). Check the Endpoint, API key, connection, and collection names.'

with st.sidebar:
    st.header('Model')
    st.code(MODEL_NAME)
    st.code(RERANKER_NAME)
    st.caption('Pretrained; inference only. Runs on this computer.')
    st.header('Qdrant connection')
    url = st.text_input('Qdrant HTTPS Endpoint', placeholder='https://your-cluster.cloud.qdrant.io')
    key = st.text_input('API key', type='password')
    cv_collection = st.text_input('CV collection', value='cv_embeddings')
    job_collection = st.text_input('Job collection', value='job_embedding')
    if st.button('Test connection'):
        client = None
        try:
            client = connect(url, key)
            check_collection(client, cv_collection)
            check_collection(client, job_collection)
            st.success('Connected. Both collections have the correct configuration.')
        except Exception as error:
            st.error(error_message(error))
        finally:
            if client is not None:
                client.close()



def extract_text(file):
    from io import BytesIO
    data = file.getvalue()
    ext = file.name.lower().rsplit('.', 1)[-1]
    if ext == 'pdf':
        from pypdf import PdfReader
        text = '\n'.join(page.extract_text() or '' for page in PdfReader(BytesIO(data)).pages)
    elif ext == 'docx':
        from docx import Document
        doc = Document(BytesIO(data))
        text = '\n'.join([p.text for p in doc.paragraphs] + [' | '.join(c.text for c in r.cells) for t in doc.tables for r in t.rows])
    else:
        text = data.decode('utf-8-sig')
    if not text.strip():
        raise ValueError(f'No extractable text in {file.name}. Use a text-based CV, not a scanned image.')
    return text.strip()

st.title('Kawader - Candidate Matching Experiment')
st.caption('Upload prepared CVs. IDs are generated automatically. Only vectors and metadata are sent to Qdrant.')
job_text = st.text_area('Job Description', height=220)
uploads = st.file_uploader('Upload CVs', type=['pdf','docx','txt'], accept_multiple_files=True)
st.caption('Use text-based CVs containing the required sections. This experiment extracts text, not structured fields.')
if st.button('Run Matching & Ranking', type='primary'):
    st.session_state.pop('matching_result', None)
    client = None
    timings = {}
    total_start = time.perf_counter()
    try:
        job_text = job_text.strip()
        if not job_text or not uploads:
            raise ValueError('Enter a job description and upload at least one CV.')
        t = time.perf_counter()
        records = [(str(uuid4()), f.name, extract_text(f)) for f in uploads]
        timings["Text extraction"] = time.perf_counter() - t
        run_id = str(uuid4())
        if cv_collection == job_collection:
            raise ValueError('Use different collections for jobs and CVs.')
        from qdrant_client.models import PointStruct, Filter, FieldCondition, MatchValue, PayloadSchemaType
        client = connect(url, key)
        info = check_collection(client, cv_collection)
        check_collection(client, job_collection)
        if JOB_SCOPE_FIELD not in (info.payload_schema or {}):
            client.create_payload_index(cv_collection, JOB_SCOPE_FIELD, PayloadSchemaType.KEYWORD, wait=True)
        with st.spinner('Encoding job and CVs...'):
            t = time.perf_counter()
            model = load_model()
            timings["Embedding model loading / cache"] = time.perf_counter() - t
            t = time.perf_counter()
            query = model.encode([job_text], prompt=f'Instruct: {DEFAULT_TASK}\nQuery:', normalize_embeddings=True, convert_to_numpy=True)[0]
            timings["Job embedding"] = time.perf_counter() - t
            t = time.perf_counter()
            vectors = model.encode([r[2] for r in records], batch_size=8, normalize_embeddings=True, convert_to_numpy=True)
            timings["CV embeddings"] = time.perf_counter() - t
            if not np.isfinite(query).all() or not np.isfinite(vectors).all():
                raise ValueError('Invalid embedding values.')
            t = time.perf_counter()
            client.upsert(job_collection, [PointStruct(id=run_id, vector=query.tolist(), payload={'model': MODEL_NAME, 'text_hash': text_hash(job_text)})], wait=True)
            points = []
            for (cid, name, txt), vec in zip(records, vectors):
                points.append(PointStruct(id=str(uuid5(NAMESPACE_URL, f'{run_id}:{cid}')), vector=vec.tolist(), payload={JOB_SCOPE_FIELD: run_id, 'cv_id': cid, 'model': MODEL_NAME, 'text_hash': text_hash(txt)}))
            for i in range(0, len(points), 50):
                client.upsert(cv_collection, points[i:i+50], wait=True)
            timings["Qdrant storage"] = time.perf_counter() - t
        with st.spinner('Searching Qdrant and reranking...'):
            t = time.perf_counter()
            hits = client.query_points(collection_name=cv_collection, query=query.tolist(), query_filter=Filter(must=[FieldCondition(key=JOB_SCOPE_FIELD, match=MatchValue(value=run_id))]), limit=min(RERANK_LIMIT,len(records)), with_payload=True).points
            timings["Qdrant retrieval"] = time.perf_counter() - t
            lookup = {cid:(name,txt) for cid,name,txt in records}
            candidates = []
            for rank, hit in enumerate(hits,1):
                cid = hit.payload['cv_id']
                candidates.append(({'cv_id':cid,'rank':rank,'similarity':float(hit.score)}, lookup[cid][1]))
            if len(candidates) != min(RERANK_LIMIT,len(records)) or len({h['cv_id'] for h,_ in candidates}) != len(candidates):
                raise ValueError('Incomplete or duplicate search results.')
            t = time.perf_counter()
            load_reranker()
            timings["Reranker loading / cache"] = time.perf_counter() - t
            t = time.perf_counter()
            rows, truncated = rerank(job_text, candidates)
            timings["Re-ranking"] = time.perf_counter() - t
            for row in rows:
                row['File'] = lookup[row['CV ID']][0]
            timings["Total processing"] = time.perf_counter() - total_start
            print(f"\n--- Kawader latency: {len(records)} CVs, {len(rows)} re-ranked ---", flush=True)
            for stage, seconds in timings.items():
                print(f"{stage}: {seconds:.2f} seconds", flush=True)
            st.session_state['matching_result'] = (run_id, rows, truncated, len(records), timings)
    except Exception as error:
        st.error(error_message(error))
    finally:
        if client is not None:
            client.close()
result = st.session_state.get('matching_result')
if result:
    run_id, rows, truncated, count, timings = result
    st.caption(f'Job ID: {run_id} | {count} CVs | {len(rows)} reranked')
    st.dataframe(rows, hide_index=True, use_container_width=True)
    st.subheader('Processing Time (Latency)')
    st.dataframe([{'Stage': stage, 'Seconds': round(seconds, 2)} for stage, seconds in timings.items()], hide_index=True, use_container_width=True)
    if truncated:
        st.warning('Some CVs were truncated for reranking: ' + ', '.join(map(str,truncated)))
