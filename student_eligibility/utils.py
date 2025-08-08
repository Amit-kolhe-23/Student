from datetime import datetime

def generate_student_id() -> str:
    """Generate a unique student ID based on current timestamp."""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")  
    return f"STU{timestamp}"
