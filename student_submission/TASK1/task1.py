from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app=FastAPI()

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    port="3308",
    password="vedika@2006",
    database="college_db"
)

print("Database connected successfully")
class Student(BaseModel):
    name:str
    email:EmailStr
    course:str



@app.get("/")
def info():
    return{
 "result":"Hello this is Task 1"
    }


@app.post("/access")
def access(student:Student):
     return {
        "name": student.name,
        "email": student.email,
        "course":student.course
    }

@app.post("/data", status_code=201)
def create_student(student: Student):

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