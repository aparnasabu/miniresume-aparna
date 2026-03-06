# Mini Resume Collector API

This project is a REST API built using **FastAPI** that allows uploading and managing candidate resumes.

The API allows:
- Uploading candidate resume and details
- Storing candidate metadata in memory
- Filtering candidates by skill, experience, and graduation year
- Fetching candidate by ID
- Deleting candidate

---

## Python Version

Python 3.10+

---

## Installation

Clone the repository

git clone https://github.com/yourusername/miniresume-aparna.git

Navigate to project folder

cd miniresume-aparna

Create virtual environment

python -m venv venv

Activate environment

Windows:
venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

---

## Run the Application

uvicorn main:app --reload

---

## API Documentation

After running the server open:

http://127.0.0.1:8000/docs

Swagger UI will display all API endpoints.

---

## API Endpoints

### Health Check
GET /health

Returns API status.

### Upload Candidate
POST /candidates

Upload candidate details and resume file.

Required fields:

- full_name
- dob
- contact_number
- contact_address
- education_qualification
- graduation_year
- years_of_experience
- skill_set
- resume file

Example skill format:

Python,FastAPI,SQL

---

### List Candidates
GET /candidates

Optional filters:

- skill
- experience
- graduation_year

Example:

/candidates?skill=Python

---

### Get Candidate By ID

GET /candidates/{candidate_id}

---

### Delete Candidate

DELETE /candidates/{candidate_id}

---

## Resume File Types Supported

- PDF
- DOC
- DOCX