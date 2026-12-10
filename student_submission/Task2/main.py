
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from db import get_connection

app = FastAPI()

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


@app.post("/students", status_code=201)
def create_student(student: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (student.name, student.email, student.course)

    cursor.execute(query, values)
    connection.commit()

    student_id = cursor.lastrowid

    cursor.close()

    return {
        "message": "Student created successfully",
        "id": student_id
    }
