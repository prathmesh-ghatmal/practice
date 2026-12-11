from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

class StudentCreate(BaseModel):
    sName: str
    email: EmailStr
    course: str

app=FastAPI()
@app.get("/health")
def health():
    return{
        "result":"I am fine"
    }

@app.post("/student")
def student(data: StudentCreate):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="sql@7314",
        database="student"
    )
    cursor = connection.cursor()

    query = """
    INSERT INTO student (sName, email, course)
    VALUES (%s, %s, %s)
    """
    values = (data.sName, data.email, data.course)
    cursor.execute(query, values)

    connection.commit()
   

    return {
        "message": "Student inserted successfully",
        "fields":data.sName+" "+data.email+" "+data.course
    }