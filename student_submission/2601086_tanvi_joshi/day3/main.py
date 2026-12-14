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


@app.get("/student")
def get_student():
    cursor =connection.cursor(dictionary=True)
    cursor.execute("SELECT * from student")
    student=cursor.fetchall()
    cursor.close()
    return student
