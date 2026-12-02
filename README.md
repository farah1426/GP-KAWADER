# KAWADER – AI-Powered Applicant Tracking System (ATS)

KAWADER is an AI-powered Applicant Tracking System (ATS) designed to improve the recruitment process by helping HR professionals manage job applications, process candidate CVs, and support candidate evaluation through AI-based matching and ranking.

The system consists of two main portals:

- **Candidate Portal:** Enables applicants to manage their profiles, explore job opportunities, upload CVs, and apply for jobs.
- **HR Portal:** Designed to support HR professionals in managing recruitment activities and evaluating candidates.

KAWADER aims to make recruitment more efficient through AI-assisted candidate evaluation while ensuring that **the final hiring decision remains under HR control**.

---

## Project Objectives

- Simplify the job application and recruitment process.
- Automate CV information extraction and structuring.
- Support semantic matching between job descriptions and candidate CVs.
- Improve candidate ranking through AI-based reranking.
- Provide HR professionals with structured candidate information to support recruitment decisions.

---

## Implemented Features – Release 1

Release 1 focuses on the Candidate Portal, CV processing, and the development and evaluation of AI-based candidate matching components.

### 1. Candidate Portal

- User registration and login.
- Candidate profile management.
- Browse and search available job opportunities.
- Upload PDF CVs.
- Apply for job opportunities.
- Reuse an existing CV saved in the candidate profile.
- Review extracted CV information before submitting an application.

### 2. CV Processing

The CV processing component extracts and structures candidate information from PDF documents.

**Key capabilities:**

- PDF text and layout extraction using PyMuPDF.
- Support for multi-page and two-column CV layouts.
- Extraction into five structured sections:

| Section | Extracted Information |
|---|---|
| Education | Academic qualifications and educational background |
| Experience | Previous work experience |
| Skills | Technical and professional skills |
| Languages | Languages and proficiency information |
| Certifications | Professional certificates and qualifications |

Additional capabilities:

- Removal of sensitive personal information.
- Structured data validation using Pydantic.
- Optional NLP processing using spaCy.

### 3. AI-Based Candidate Matching and Ranking

The AI ranking component was developed and evaluated separately from the main PHP web application.

| Component | Technology | Purpose |
|---|---|---|
| Embedding Generation | Qwen3-Embedding-0.6B | Generate normalized 1024-dimensional embeddings |
| Vector Database | Qdrant Cloud | Store and retrieve job and CV embeddings |
| Semantic Search | Cosine Similarity | Retrieve relevant candidates based on semantic similarity |
| Reranking | Qwen3-Reranker-0.6B | Improve the ordering of the top 20 retrieved candidates |

**AI workflow:**

1. Generate embeddings for job descriptions and candidate CVs.
2. Store the generated embeddings in Qdrant Cloud.
3. Retrieve relevant candidates using cosine similarity.
4. Select the top 20 candidates.
5. Apply Qwen3-Reranker-0.6B to improve candidate ranking.

**Important:** The embedding generation, Qdrant retrieval, and reranking components have been developed and tested independently. They have not yet been fully integrated into the main PHP web application.

### 4. Dataset and Evaluation

The AI ranking experiments were evaluated using a synthetic dataset.

| Evaluation Item | Result |
|---|---:|
| Job Descriptions | 6 |
| CVs per Job Description | 100 |
| Total CVs | 600 |
| Initial Average nDCG@10 | 0.693 |
| Average nDCG@10 After Reranking | 0.795 |

**Evaluation Result:**

The average nDCG@10 improved from **0.693 to 0.795** after applying the reranking model, demonstrating an improvement in the quality of the candidate ranking results within the experimental dataset.

---

## Planned Features – Release 2

Release 2 focuses on completing the HR recruitment workflow and integrating the AI ranking components into the main application.

The following functionalities are planned and have not yet been implemented:

| Planned Feature | Description |
|---|---|
| HR Job Posting Management | Enable HR professionals to create and manage job postings. |
| Candidate Ranking Dashboard | Display ranked candidates for each job opportunity. |
| Knockout Rules Engine | Identify candidates who do not meet mandatory job requirements. |
| RAG-Based AI Explanation Reports | Generate evidence-based explanations for candidate evaluation results. |
| Candidate Comparison | Compare candidates based on relevant qualifications and requirements. |
| Candidate Search and Filtering | Search and filter candidates using relevant criteria. |
| Ranking Override | Allow HR professionals to manually adjust candidate rankings. |
| HR Review and Final Decision Workflow | Support HR review and final recruitment decisions. |

**Human-in-the-loop approach:** AI provides matching, ranking, and evaluation support. HR professionals remain responsible for reviewing candidates and making the final hiring decisions.

---

## Product Roadmap

KAWADER follows a six-phase development roadmap.

| Phase | Development Stage | Status |
|---|---|---|
| 1 | Project Planning and Environment Setup | Completed |
| 2 | CV Processing and Embedding Generation | Completed |
| 3 | AI-Based Candidate Reranking | Developed and evaluated separately |
| 4 | Knockout Rules Engine | Planned – Release 2 |
| 5 | Candidate Ranking Dashboard and HR Review | Planned – Release 2 |
| 6 | Recruitment Workflow Integration | Planned – Release 2 |

The roadmap reflects the project's current development progress and distinguishes completed experimental components from the remaining integration and HR workflow development.

---

## Technologies Used

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | PHP, Python |
| API Framework | FastAPI |
| Database | MySQL |
| PDF Processing | PyMuPDF |
| Data Validation | Pydantic |
| Natural Language Processing | spaCy (Optional) |
| Embedding Model | Qwen3-Embedding-0.6B |
| Reranking Model | Qwen3-Reranker-0.6B |
| Vector Database | Qdrant Cloud |
| Experiment Interface | Streamlit |

---

## Project Structure

The repository is organized into the following main components:

```text
KAWADER/
│
├── pages/
│   └── PHP application pages
│
├── Database_kawader/
│   └── Database-related files
│
├── ai/
│   ├── ai_ranking_experiments/
│   │   └── AI ranking experiments
│   │
│   └── CV Parser/
│       └── CV processing components
│
├── uploads/
│   └── Uploaded files
│
├── start_kawader_api.bat
│
└── requirements.txt
