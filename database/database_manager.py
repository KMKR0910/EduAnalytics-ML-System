import sqlite3


conn = sqlite3.connect("EduAnalytics_students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    attendance REAL,
    lms_usage REAL,
    study_hours REAL,
    marks REAL
)
""")

# Insert sample data
data = [
    (1, 'Kasun', 85, 70, 3, 75),
    (2, 'Nimal', 60, 40, 2, 50),
    (3, 'Saman', 90, 85, 5, 88),
    (4, 'Kamal', 55, 30, 1, 45),
    (5, 'Sunil', 78, 65, 4, 72),
    (6, 'Amal', 92, 90, 6, 91),
    (7, 'Ravi', 68, 50, 3, 60)
]

cursor.executemany("INSERT OR REPLACE INTO students VALUES (?, ?, ?, ?, ?, ?)", data)

conn.commit()
conn.close()

print("Database created successfully!")