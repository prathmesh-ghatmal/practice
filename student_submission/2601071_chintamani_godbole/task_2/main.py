from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

# Database connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="college_db"
)

# Student model
class Student(BaseModel):
    name: str
    email: EmailStr
    course: str


# Insert student data
@app.post("/students")
def add_student(student: Student):

    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (student.name, student.email, student.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()

    return {"message": "Student added successfully"}