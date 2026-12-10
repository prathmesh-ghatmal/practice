from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from db import get_connection
class StudentCreate(BaseModel):
    name: str
    email:EmailStr
    course:str
app=FastAPI()

@app.post("/student")
def student(data:StudentCreate):
    
    connection = get_connection()
    cursor = connection.cursor()
    query = """insert into student(name, email,course) value(%s, %s, %s)"""

    values =(data.name, data.email, data.course)
    cursor.execute(query, values)
    connection.commit()
    student_id = cursor.lastrowid
    cursor.close()
    return{
        "result": "hello",
        "id":student_id
    }

@app.get("/name")
def name(data:StudentCreate):
    return{
        "result": data.name
    }
@app.get("/email")
def email(data:StudentCreate):
    return{
        "result": data.email
    }
@app.get("/course")
def course(data:StudentCreate):
    return{
        "result": data.course
    }

@app.get("/")
def greet():
    return{
        "result":"everything looks good"
    }