from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware

from database import save_student_record
from eligibility_checker import check_eligibility
from logger import log_input, log_output
from models import StudentInput, StudentOutput
from utils import generate_student_id
from validator import (
    is_valid_age, is_valid_course, is_valid_gender,
    is_valid_marks, is_valid_name
)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Student Eligibility API is running. Visit /docs to test."}

@app.post("/check-eligibility", response_model=StudentOutput)
def check_student(data: StudentInput):
    try:
        # Validate input
        if not is_valid_name(data.name):
            raise HTTPException(status_code=400, detail="Invalid name format.")
        if not is_valid_age(data.age):
            raise HTTPException(status_code=400, detail="Age must be between 17 and 25.")
        if not is_valid_gender(data.gender):
            raise HTTPException(status_code=400, detail="Invalid gender.")
        if not is_valid_marks(data.marks):
            raise HTTPException(status_code=400, detail="Marks must be 6 integers between 0 and 100.")
        if not is_valid_course(data.desired_course):
            raise HTTPException(status_code=400, detail="Course is not available.")

        # Process input
        student_id = generate_student_id()
        input_dict = data.dict()
        input_dict["gender"] = input_dict["gender"].capitalize()

        # Run eligibility logic
        result = check_eligibility(input_dict)

        # Save logs and DB
        log_input(student_id, input_dict)
        log_output(student_id, result)
        save_student_record(student_id, data.name, input_dict, result)

        #Return output
        return StudentOutput(
            student_id=student_id,
            eligible=result["eligible"],
            message=result["message"],
            recommended_courses=result["recommended_courses"]
        )

    except HTTPException as he:
        raise he
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
