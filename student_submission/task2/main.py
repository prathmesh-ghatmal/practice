from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector


app = FastAPI()

connection = mysql.connector.connect(
        host="localhost",
        user="sahil",
        password="",
        database="api_db", 
    )

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


@app.post("/insert")
def create_student(data: StudentCreate):

    cursor = connection.cursor()

    query = """
    INSERT INTO students (Stud_name, email, course)
    VALUES (%s, %s, %s)
    """
    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    return {"message": "Student inserted successfully"}