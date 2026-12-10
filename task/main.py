from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

@app.post("/students")
def create_student(student: StudentCreate):

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="VAO"
    )

    cursor = connection.cursor()

    query = """
        INSERT INTO Students (name, email, course)
        VALUES (%s, %s, %s)
    """

    values = (student.name, student.email, student.course)

    cursor.execute(query, values)
    connection.commit()

    return {
        "message": "Student inserted successfully",
        "student_id": cursor.lastrowid,
        "name": student.name,
        "email": student.email,
        "course": student.course
    }
