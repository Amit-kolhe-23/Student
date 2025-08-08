-- Student Eligibility Checker API --

This FastAPI project evaluates a student's eligibility for various college courses based on marks, age, exam, and desired course. It also recommends suitable alternatives if the student is ineligible.

---------


-Validates student data (name, age, gender, marks, etc.)
-Calculates average using `numpy`
-Suggests alternative courses using `pandas`
-Saves records to SQLite
-Full input validation and error handling
-Logs input and output separately

---

Project Structure

student_eligibility/
│
├── main.py 
├── models.py 
├── validator.py 
├── eligibility_checker.py 
├── database.py 
├── utils.py 
├── logger.py 
└── requirements.txt 

