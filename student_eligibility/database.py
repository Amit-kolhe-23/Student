import sqlite3
import json
from datetime import datetime

def get_connection():
    return sqlite3.connect("students.db")

# -----------------------
def create_table():
    """Create student_records table if it doesn't exist"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            name TEXT,
            input_json TEXT,
            output_json TEXT,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

# ---------------------------
def save_student_record(student_id: str, name: str, input_data: dict, output_data: dict):
    """Save student input/output as JSON in DB"""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM student_records WHERE name = ?", (name,))

    timestamp = datetime.now().isoformat()
    cursor.execute("""
        INSERT INTO student_records (student_id, name, input_json, output_json, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        student_id,
        name,
        json.dumps(input_data),
        json.dumps(output_data),
        timestamp
    ))

    conn.commit()
    conn.close()
