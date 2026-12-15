from fastapi import FastAPI
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="student_db"
)

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "API is running"
    }

@app.get("/student")
def get_students():
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()
    cursor.close()
    return students