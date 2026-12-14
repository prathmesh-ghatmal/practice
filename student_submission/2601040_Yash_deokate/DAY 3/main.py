
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

# Student data model
class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


# Database connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="fastapiprac"
    )


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }


# Insert student
@app.post("/student")
def create_student(data: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO student (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student inserted successfully"
    }


# Get all students
@app.get("/students")
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM student")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return students
