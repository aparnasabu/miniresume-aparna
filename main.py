from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from typing import Optional
import shutil
import os

from storage import storage
from utils import validate_file_extension

app = FastAPI(
    title="Mini Resume Collector API",
    version="1.0.0"
)

UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/candidates", status_code=201)
async def create_candidate(
    full_name: str = Form(...),
    dob: str = Form(...),
    contact_number: str = Form(...),
    contact_address: str = Form(...),
    education_qualification: str = Form(...),
    graduation_year: int = Form(...),
    years_of_experience: float = Form(...),
    skill_set: str = Form(...),
    resume: UploadFile = File(...)
):

    validate_file_extension(resume.filename)

    file_path = os.path.join(UPLOAD_FOLDER, resume.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    skills = [skill.strip() for skill in skill_set.split(",")]

    candidate_data = {
        "full_name": full_name,
        "dob": dob,
        "contact_number": contact_number,
        "contact_address": contact_address,
        "education_qualification": education_qualification,
        "graduation_year": graduation_year,
        "years_of_experience": years_of_experience,
        "skill_set": skills,
        "resume_file": file_path
    }

    candidate_id = storage.add_candidate(candidate_data)

    return {
        "message": "Candidate created successfully",
        "candidate_id": candidate_id
    }


@app.get("/candidates")
def list_candidates(
    skill: Optional[str] = None,
    experience: Optional[float] = None,
    graduation_year: Optional[int] = None
):

    candidates = storage.get_all()

    results = []

    for cid, data in candidates.items():

        if skill and skill not in data["skill_set"]:
            continue

        if experience and data["years_of_experience"] < experience:
            continue

        if graduation_year and data["graduation_year"] != graduation_year:
            continue

        results.append({
            "candidate_id": cid,
            **data
        })

    return results


@app.get("/candidates/{candidate_id}")
def get_candidate(candidate_id: str):

    candidate = storage.get_by_id(candidate_id)

    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")

    return {
        "candidate_id": candidate_id,
        **candidate
    }


@app.delete("/candidates/{candidate_id}", status_code=204)
def delete_candidate(candidate_id: str):

    deleted = storage.delete(candidate_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Candidate not found")

    return