KAWADER

AI-Powered Applicant Tracking System

⸻

1. Project Overview

KAWADER is an Applicant Tracking System (ATS) designed to support HR professionals in managing job postings, applications, and candidate information.

The system consists of two main portals: the Candidate Portal and the HR Portal. It combines recruitment management with AI technologies to support candidate evaluation and hiring decisions.

2. Key Features

* Candidate and HR account management.
* Job posting and application management.
* PDF CV uploading.
* CV parsing and information extraction into five sections.
* Sensitive information removal.
* Review of extracted CV data before application submission.
* Standalone semantic matching and candidate ranking experiments.

3. Technologies Used

Component	Technologies
Frontend	HTML, CSS, JavaScript
Backend	PHP, Python, FastAPI
Database	MySQL
CV Processing	PyMuPDF, spaCy, Pydantic
Embedding Model	Qwen3-Embedding-0.6B
Reranking Model	Qwen3-Reranker-0.6B
Vector Database	Qdrant Cloud

4. Project Structure

The repository contains the following main components:

Directory / File	Description
pages/	Candidate and HR portal pages
Database_kawader/	MySQL database files
ai/cv_parser/	CV processing and information extraction
ai/ai_ranking_experiments/	Embedding, ranking, and reranking experiments
api/	Supporting API endpoints
images/	Project images and logos
uploads/	CV file storage directory
start_kawader_api.bat	CV processing API startup script

5. Requirements

The project requires:

* Python
* PHP
* MySQL Server
* Apache or a local web server (e.g., WAMP or XAMPP)
* Git
* Qdrant Cloud account for standalone AI experiments

Python Dependencies: All required Python libraries and dependencies are listed in the provided requirements.txt file.

6. Installation and Setup

6.1 Clone the Repository

git clone https://github.com/farah1426/GP-KAWADER.git

6.2 Database Setup

1. Start MySQL Server.
2. Create a database named kawader_db.
3. Import the provided SQL database script.
4. Configure the database connection settings.

6.3 Python Environment Setup

Create a virtual environment:

python -m venv .venv

Activate the environment:

.venv\Scripts\activate

Install the required dependencies:

pip install -r ai/requirements.txt

6.4 CV Processing API

Run the startup script:

start_kawader_api.bat

The FastAPI service runs on port 8001.

API Documentation:

http://127.0.0.1:8001/docs

6.5 Web Application Execution

1. Start Apache and MySQL.
2. Ensure the database connection is configured.
3. Open the project through the local web server.
4. Access the application using your browser.

7. AI Components and Experiments

The standalone AI experiments include:

Qwen3-Embedding-0.6B

Generates normalized 1024-dimensional vectors representing CVs and job descriptions.

Qdrant

Stores and retrieves job and CV embeddings using Cosine Similarity.

Qwen3-Reranker-0.6B

Refines candidate rankings based on job requirements.

These components have been developed and tested separately, and their integration with the main web application is not yet completed.

Future Development:

* RAG-based explanation reports.
* Knockout Rules Engine.
* Integration of AI components with the main web application.

8. Database Management

KAWADER uses MySQL to store:

* User accounts and profiles.
* Job postings and applications.
* CV file information.
* Extracted CV sections:
    * Skills
    * Education
    * Experience
    * Certifications
    * Languages

Original CV files are stored in the server’s upload directory, while their file paths and related information are maintained in MySQL.

Qdrant is used separately to store job and CV embeddings with their associated metadata.

9. GitHub Repository

Repository Link:

https://github.com/farah1426/GP-KAWADER

The repository contains the project source code, database scripts, documentation, and development history.

10. Project Team

Supervisor: Dr. Khulood Alyahya

Team Members:

* Alanoud Alhudhaif
* Aleen Aldosari
* Farah Ahmed
* Juri Alzaheim
* Dhay Alanazi

⸻

<p align="center">
  **KAWADER – Supporting Smarter Recruitment Decisions**
</p>
