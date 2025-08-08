import os
import json
from datetime import datetime

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# -----
def log_input(student_id: str, input_data: dict):
    """Save input data as JSON log file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{LOG_DIR}/input_{student_id}_{timestamp}.log"
    
    with open(filename, "w") as f:
        json.dump(input_data, f, indent=4)

# -------
def log_output(student_id: str, output_data: dict):
    """Save output data as JSON log file"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{LOG_DIR}/output_{student_id}_{timestamp}.log"
    
    with open(filename, "w") as f:
        json.dump(output_data, f, indent=4)
