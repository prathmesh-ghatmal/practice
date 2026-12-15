from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel, EmailStr

app = FastAPI()

# Database Connection Function
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Your_Password",
        database="studentt"
    )


class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


@app.get("/Welcome")
def home():
    return {
        "message": "Welcome to my first API"
    }


# creating and Inserting
@app.post("/insert")
def insert(data: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    query = "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)"

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student inserted successfully"
    }


# Reading
@app.get("/students")
def get_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return students

@app.put("/update/{stu_id}")
def get_stu_id(stu_id: int, data: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students WHERE stu_id = %s", (stu_id,))
    student = cursor.fetchone()

    if student is None:
        cursor.close()
        connection.close()
        return {"error": "Student not found"}

    query = "UPDATE students SET name = %s,email = %s,course = %s WHERE stu_id = %s"

    values = (data.name, stu_id)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student name updated successfully"
    }
    
@app.delete("/delete_student/{stu_id}")
def delete_student(stu_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    # Step 1: Check whether student exists
    cursor.execute(
        "SELECT * FROM student WHERE id = %s",
        (stu_id,)
    )

    result = cursor.fetchone()

    if result is None:
        cursor.close()
        connection.close()
        return {"error": "Student not found"}

    # Step 2: Delete student
    cursor.execute(
        "DELETE FROM student WHERE id = %s",
        (stu_id,)
    )

    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student deleted successfully",
        "student_id": stu_id
    }