
import numpy as np
import pandas as pd

COURSE_CUTOFF = {
    "Computer Science Engineering": 75,
    "Mechanical Engineering": 70,
    "Electrical Engineering": 70,
    "Civil Engineering": 65,
    "Electronics and Communication Engineering": 70,
    "MBBS": 85,
    "BDS": 80,
    "BAMS": 75,
    "BHMS": 75,
    "BPT": 70
}

OTHER_COURSES = [
    "B.Com", "BBA", "BBM", "CA",
    "BA in History", "BA in Psychology", "BA in Sociology",
    "BA in Political Science", "BA in English"
]
# --------
def calculate_percentage(marks: list) -> float:
    """Calculate average percentage using numpy."""
    return float(np.mean(marks))
# ------------
def check_eligibility(data: dict) -> dict:
    name = data["name"]
    age = data["age"]
    gender = data["gender"]
    marks = data["marks"]
    qualification_exam = data["qualification_exam"]
    desired_course = data["desired_course"]

    percentage = calculate_percentage(marks)
    eligible = False
    message = ""
    recommended_courses = []

    if desired_course in COURSE_CUTOFF:
        required_exam = "JEE" if desired_course in [
            "Computer Science Engineering", "Mechanical Engineering", "Electrical Engineering",
            "Civil Engineering", "Electronics and Communication Engineering"
        ] else "NEET"

        if qualification_exam.upper() == required_exam and percentage >= COURSE_CUTOFF[desired_course]:
            eligible = True
            message = f"Eligible for {desired_course}"
        else:
            eligible = False
            message = f"Not eligible for {desired_course}"

    elif desired_course in OTHER_COURSES:
        eligible = True
        message = f"Eligible for {desired_course}"
    
    else:
        eligible = False
        message = f"{desired_course} is not offered or invalid."

    if not eligible:
        recommended_courses = recommend_similar_courses(percentage)

    return {
        "eligible": eligible,
        "message": message,
        "recommended_courses": recommended_courses
    }

# --------

def recommend_similar_courses(percentage: float) -> list:
    """Use pandas to suggest courses below cutoff."""
    data = {
        "Course": list(COURSE_CUTOFF.keys()),
        "Cutoff": list(COURSE_CUTOFF.values())
    }
    df = pd.DataFrame(data)
    recommended = df[df["Cutoff"] <= percentage]["Course"].tolist()
    recommended += OTHER_COURSES
    return recommended
