from pydantic import BaseModel
from datetime import date
from typing import List


class Candidate(BaseModel):
    full_name: str
    dob: date
    contact_number: str
    contact_address: str
    education_qualification: str
    graduation_year: int
    years_of_experience: float
    skill_set: List[str]