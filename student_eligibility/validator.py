import re

ALLOWED_GENDERS = {'Male','Female','other'}
ALLOWED_COURSE = [
    "Computer Science Engineering",
    "Mechanical Engineering",
    "Electrical Engineering",
    "Civil Engineering",
    "Electronics and Communication Engineering",
    "MBBS", "BDS", "BAMS", "BHMS", "BPT",
    "B.Com", "BBA", "BBM", "CA",
    "BA in History", "BA in Psychology", "BA in Sociology",
    "BA in Political Science", "BA in English"
]

def is_valid_name(name: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z ]+", name.strip()))

def is_valid_age(age: int) -> bool:
    return 17 <= age <= 25

def is_valid_gender(gender: str) -> bool:
    return gender.capitalize() in ALLOWED_GENDERS

def is_valid_marks(marks: list) -> bool:
    return isinstance(marks, list) and len(marks) == 6 and all(isinstance(m, int) and 0 <= m <= 100 for m in marks)


def is_valid_course(course: str) -> bool:
    return course in ALLOWED_COURSE

