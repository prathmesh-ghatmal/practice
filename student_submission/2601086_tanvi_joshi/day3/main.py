from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="sql@7314",
    database="student"
)

app=FastAPI()
@app.get("/health")
def health():
    return{
        "result":"I am fine"
    }

class StudentCreate(BaseModel):
    sName: str
    email: EmailStr
    course: str

# read function in api
@app.get("/student")
def get_student():
    cursor =connection.cursor(dictionary=True)
    cursor.execute("SELECT * from student")
    student=cursor.fetchall()
    cursor.close()
    return student

# update the student
@app.put("/students/{sName}")
def update_student(sName: varchar(10), student: StudentCreate):

    cursor = connection.cursor()

    query = """
    UPDATE students
    SET sName = %s, email = %s, course = %s
    WHERE sName = %s
    """

    values = (
        student.sName,
        student.email,
        student.course,
        
    )

    cursor.execute(query, values)
    connection.commit()

    updated_rows = cursor.rowcount
    cursor.close()

    if updated_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student updated successfully"}