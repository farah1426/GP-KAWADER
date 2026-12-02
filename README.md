KAWADER – AI-Powered Applicant Tracking System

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

* Frontend: HTML, CSS, JavaScript.
* Backend: PHP, Python, FastAPI.
* Database: MySQL.
* CV Processing: PyMuPDF, spaCy, Pydantic.
* Embedding Model: Qwen3-Embedding-0.6B.
* Reranking Model: Qwen3-Reranker-0.6B.
* Vector Database: Qdrant Cloud.

4. Project Structure

The repository contains the following main components:

* pages/ – Candidate and HR portal pages.
* Database_kawader/ – MySQL database files and configuration.
* ai/ – AI-related project components.
* ai/cv_parser/ – CV processing, information extraction, and sensitive information removal.
* ai/ai_ranking_experiments/ – Standalone embedding, ranking, and reranking experiments using Qdrant.
* api/ – Supporting API endpoints.
* images/ – Project images and logos.
* uploads/ – CV file storage directory.
* start_kawader_api.bat – Script for starting the CV processing API.

5. Prerequisites

The following software and services are required:

* Python 3.10 or later.
* PHP.
* MySQL Server.
* Apache or a local web server (e.g., WAMP or XAMPP).
* Git.
* Qdrant Cloud account for standalone AI experiments.

All required Python libraries and dependencies are listed in the provided requirements.txt file.

6. Installation and Setup

6.1 Clone the Repository

git clone https://github.com/farah1426/GP-KAWADER.git

Place the project folder inside the local web server directory, such as htdocs for XAMPP or WAMP.

6.2 Database Setup

1. Start MySQL Server.
2. Open phpMyAdmin or MySQL Workbench.
3. Create a database named kawader_db.
4. Import Database_kawader/kawader_db.sql.
5. Copy Database_kawader/config.example.php and rename the copy to config.local.php.
6. Update the database credentials in config.local.php.

6.3 Python Environment Setup

From the project root directory, create a virtual environment:

python -m venv .venv

Activate it:

.venv\Scripts\activate

Install the required dependencies:

pip install -r ai/requirements.txt

For improved text and organization detection, install the optional spaCy language model:

python -m spacy download en_core_web_sm

6.4 CV Processing API

The project includes a Windows startup script:

start_kawader_api.bat

Run this file from the project directory to start the FastAPI service.

The service runs locally on:

http://127.0.0.1:8001

API documentation:

http://127.0.0.1:8001/docs

Keep the terminal window open while using CV processing.

6.5 Web Application Execution

1. Start Apache and MySQL from WAMP or XAMPP.
2. Ensure the database configuration is correct.
3. Open the project through the local web server.
4. Access the application through the browser.

Example:

http://localhost/GP-KAWADER/pages/home.html

7. AI Components and Experiments

The standalone AI experiments use Qwen3-Embedding-0.6B to generate normalized 1024-dimensional vectors representing CVs and job descriptions.

Qdrant stores and retrieves these vectors using Cosine Similarity.

Qwen3-Reranker-0.6B is used to refine candidate rankings based on job requirements.

These components have been developed and tested separately, and their integration with the main web application is not yet completed.

Future development includes RAG-based explanation reports and the Knockout Rules Engine.

8. Database Management

KAWADER uses MySQL to store:

* User accounts and profiles.
* Job postings and applications.
* CV file information.
* Extracted CV sections: Skills, Education, Experience, Certifications, and Languages.

Original CV files are stored in the server’s upload directory, while their file paths and related information are maintained in MySQL.

Qdrant is used separately for storing job and CV embeddings with associated metadata.

9. GitHub Repository

Repository:
https://github.com/farah1426/GP-KAWADER

The repository contains the project source code, database scripts, documentation, and development history.

Team contributions are reflected through the Git commit history.

10. Project Team

Project: KAWADER

Supervisor: Dr. Khulood Alyahya

Team Members:

* Alanoud Alhudhaif
* Aleen Aldosari
* Farah Ahmed
* Juri Alzaheim
* Dhay Alanazi
