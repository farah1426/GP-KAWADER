# KAWADER – AI-Powered Applicant Tracking System (ATS)

KAWADER is a graduation project that aims to improve and streamline the recruitment process through an intelligent Applicant Tracking System (ATS). The platform provides dedicated portals for candidates and HR personnel, supporting job management, application submission, CV processing, and AI-based recruitment experiments.

The system focuses on simplifying candidate applications, extracting structured information from CVs, and exploring semantic matching techniques to support more efficient candidate evaluation and ranking.

---

## Project Overview

KAWADER consists of two main portals:

### 1. Candidate Portal

Designed for job seekers to manage their accounts, explore job opportunities, and submit applications.

**Main functionalities:**
- Candidate registration and login.
- Account and profile management.
- Browse available job opportunities.
- Upload CVs in PDF format.
- Automatic CV parsing and information extraction.
- Review and verify extracted CV information before submitting an application.
- Apply for available positions.
- Manage submitted applications.

### 2. HR Portal

Designed for HR personnel to manage recruitment activities and candidate applications.

**Main functionalities:**
- HR registration and login.
- HR account management.
- Create and manage job postings.
- View and manage job applications.
- Access candidate application information.
- Review structured CV information extracted by the CV Processing API.

---

## Key Features

### 1. CV Uploading and Processing

- Supports PDF CV uploads.
- Uses PyMuPDF for extracting text from PDF documents.
- Processes CV content and organizes the extracted information into five structured sections:
  1. Skills
  2. Education
  3. Experience
  4. Certifications
  5. Languages
- Supports structured data validation using Pydantic.
- spaCy is available as an optional NLP component.

### 2. Sensitive Information Removal

The CV processing workflow includes removing sensitive personal information to support a more privacy-conscious recruitment process.

### 3. CV Information Review

Candidates can review the information extracted from their CVs before submitting their applications. This allows them to verify the extracted details and correct potential inaccuracies.

### 4. AI-Based Semantic Matching Experiments

The project includes standalone experiments exploring semantic similarity and intelligent candidate ranking using:

- Qwen3-Embedding-0.6B for generating text embeddings.
- Qdrant Cloud for vector storage and similarity search.
- Qwen3-Reranker-0.6B for reranking retrieved results.

These components have been developed and tested separately and are not yet fully integrated into the main web application.

### 5. Future AI Enhancements

The following features are planned for a future development phase:

- RAG-based explanation reports to provide insights into candidate ranking results.
- Knockout Rules Engine to support configurable recruitment requirements and essential qualification checks.
- Integration of the standalone AI ranking components into the main web application.

---

## Technologies Used

| Category | Technology | Purpose |
|---|---|---|
| Frontend | HTML | Web page structure |
| Frontend | CSS | Styling and responsive layouts |
| Frontend | JavaScript | Client-side functionality and interactions |
| Backend | PHP | Main web application backend |
| Backend | Python | CV processing and AI-related operations |
| API Framework | FastAPI | CV Processing API |
| Database | MySQL | User, job, and application data management |
| PDF Processing | PyMuPDF | Extracting text from PDF CVs |
| NLP | spaCy (Optional) | Natural language processing |
| Data Validation | Pydantic | Structured data validation |
| Embedding Model | Qwen3-Embedding-0.6B | Generating semantic embeddings |
| Reranking Model | Qwen3-Reranker-0.6B | Improving semantic search result ranking |
| Vector Database | Qdrant Cloud | Storing and searching vector embeddings |

---

## Project Architecture

KAWADER uses a multi-component architecture that combines a PHP-based web application with a Python-based CV Processing API.

The main components are:

1. **Frontend Layer:** Provides the Candidate and HR portals using HTML, CSS, and JavaScript.
2. **Web Application Backend:** Uses PHP to handle application functionality and database interactions.
3. **Database Layer:** Uses MySQL to store and manage application data.
4. **CV Processing API:** Uses Python and FastAPI to process uploaded CVs, extract information, and return structured results.
5. **AI Experimentation Layer:** Contains standalone embedding, vector search, and reranking experiments.

### System Workflow

1. Candidates create an account and access the Candidate Portal.
2. Candidates browse available job opportunities.
3. Candidates upload their CVs in PDF format.
4. The CV Processing API extracts and organizes CV information.
5. Sensitive information is removed as part of the processing workflow.
6. Candidates review the extracted information.
7. Candidates submit their applications.
8. HR personnel access and manage job postings and submitted applications.

---

## Project Structure

The repository is organized into directories according to the main application components and supporting resources.

| Directory / File | Description |
|---|---|
| `pages/` | Contains the Candidate and HR portal pages. |
| `Database_kawader/` | Contains MySQL database files and related database resources. |
| `ai/` | Contains the main AI-related components. |
| `ai/ai_ranking_experiments/` | Contains standalone experiments related to embeddings, candidate ranking, and reranking. |
| `api/` | Contains supporting API endpoints and related resources. |
| `images/` | Stores project images, logos, and visual assets. |
| `uploads/` | Directory designated for storing uploaded CV files. |
| `start_kawader_api.bat` | Windows batch script used to start the CV Processing API. |
| `requirements.txt` | Lists the Python dependencies required by the project. |

**Note:** The table describes the main project directories and files. Additional files may exist within each directory.

---

## Development Status

The project is being developed in multiple stages.

| Component | Current Status |
|---|---|
| Candidate Portal | Developed |
| HR Portal | Developed |
| User Account Management | Developed |
| Job Posting Management | Developed |
| Application Management | Developed |
| PDF CV Uploading | Developed |
| CV Processing API | Developed and used by the web application |
| CV Information Extraction | Implemented |
| Sensitive Information Removal | Implemented in the CV processing workflow |
| CV Information Review | Implemented |
| Qwen3-Embedding-0.6B | Developed and tested separately |
| Qdrant Cloud Integration | Developed and tested separately |
| Qwen3-Reranker-0.6B | Developed and tested separately |
| Main Application AI Ranking Integration | Pending |
| RAG-Based Explanation Reports | Planned |
| Knockout Rules Engine | Planned |

### Important Development Note

The CV Processing API is currently used by the main web application.

However, the embedding model, Qdrant vector database, and reranking model have been developed and tested as standalone components. Their integration into the main application is still pending.

RAG-based explanation reports and the Knockout Rules Engine are planned enhancements and are not part of the currently integrated application workflow.

---

## Installation and Execution Guide

Follow the instructions below to set up and run KAWADER locally.

### Prerequisites

Make sure the following tools are installed:

- Git
- PHP
- A local web server such as XAMPP, WAMP, or MAMP.
- MySQL Server
- Python 3
- pip (Python package manager)

### 1. Clone the Repository

Clone the project repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
