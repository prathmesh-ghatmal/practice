from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rakhi@28",
    database="clg_db"
)

class StudentUpdate(BaseModel):
    student_name: str
    age: int
    course: str
    city: str


@app.put("/student/{id}")
def update_student(id: int, student: StudentUpdate):
    cursor = connection.cursor()

    query = """
    UPDATE students
    SET student_name=%s,
        age=%s,
        course=%s,
        city=%s
    WHERE id=%s
    """

    values = (
        student.student_name,
        student.age,
        student.course,
        student.city,
        id
    )

    cursor.execute(query, values)
    connection.commit()
    cursor.close()

    return {"message": "Student updated successfully"}