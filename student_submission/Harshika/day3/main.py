from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from db import get_connection
import mysql.connector
# app= FastAPI()
# cursor = connection.cursor()
class StudentCreate(BaseModel):

    name: str
    email:str
    course:str
app= FastAPI()

@app.get("/health")
def health():
    return{
        "message":"Everything is fine"
    }
@app.post("/delete")
def delete():
    return{
        "message":"we will be printing something"
    }
    
# @app.post("/students")
# def students(student:StudentCreate):
    
#     connection = get_connection()
#     cursor = connection.cursor()
#     query = """insert into students(name,email,course) value(%s,%s %s)"""

#     values =(student.name, student.email, student.course)
#     cursor.execute(query, values)
#     connection.commit()
#     employee_id=cursor.lastrowid
#     cursor.close()
#     return{
#         "result": "hello",
#         "id":student_id
#     }
@app.post("/students", status_code=201)
def create_student(student: StudentCreate):
    
    connection= get_connection()

    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email,course)
    VALUES (%s, %s,%s)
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
    
@app.get("/students")
def get_students():
    connection= get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students")
    
    students= cursor.fetchall()
    cursor.close()
    return students

@app.put("/students/{student_id}")
def update_student(student_id:int, student: StudentCreate):
    connection=get_connection()
    cursor = connection.cursor()
    print(student_id)
    query="""Update students set name= %s, email=%s,course=%s 
    where id=%s
    
    """
    values=(
        student.name,
        student.email,
        student.course,
        student_id
    )
    
    cursor.execute(query, values)
    connection.commit()
    
    updated_rows=cursor.rowcount
    print(updated_rows)
    cursor.close()
    if updated_rows == 0:
        return{
            "error":"Student not found"
        }
    return{
        "message":"Students updated successfully"
    }
    
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    connection=get_connection()

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (student_id,)
    )

    connection.commit()

    deleted_rows = cursor.rowcount
    cursor.close()

    if deleted_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student deleted successfully"}