
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from db import get_connection

app = FastAPI()


# Student model
class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


# Healthcheck API
@app.get("/health")
def healthcheck():
    return {"status": "Healthy"}


# Insert student API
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


# Get all students API
@app.get("/students")
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students


# Get student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# Update student API
@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated_rows = cursor.rowcount

    cursor.close()

    if updated_rows == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student updated successfully"}


# Delete student API
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (student_id,)
    )

    connection.commit()

    deleted_rows = cursor.rowcount

    cursor.close()

    if deleted_rows == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted successfully"}
