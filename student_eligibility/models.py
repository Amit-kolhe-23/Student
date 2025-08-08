from pydantic import BaseModel
from typing import List

class StudentInput(BaseModel):
    name: str
    age: int
    gender: str
    marks: List[int]
    qualification_exam: str
    desired_course: str

class StudentOutput(BaseModel):
    student_id: str
    eligible: bool
    message: str
    recommended_courses: List[str]
