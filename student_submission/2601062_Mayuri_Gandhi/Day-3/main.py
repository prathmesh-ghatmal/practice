
from fastapi import FastAPI
import mysql.connector

app = FastAPI()

# MySQL Connection
connection = mysql.connector.connect(
    host="localhost",
    port=3307,
    user="root",
    password="root@123",
    database="Value"
)

# Health API
@app.get("/health")
def health():
    return {"status": "ok", "message": "API is running"}

# Create API
@app.post("/students")
def create_student():
    return {"message": "Student created successfully"}

# Read API
@app.get("/students")
def get_students():
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students

@app.put("/students/{student_name}")
def update_student(student_name: str):

    cursor = connection.cursor()

    query = "UPDATE students SET age = 22 WHERE name = %s"

    cursor.execute(query, (student_name,))

    connection.commit()
    cursor.close()

    return {"message": "Student updated successfully"}

