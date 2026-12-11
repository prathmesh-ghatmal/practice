from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from db import get_connection
class TeacherCreate(BaseModel):
    name: str
    email:EmailStr
    subject:str
app=FastAPI()
@app.post("/teacher")
def teacher(data:TeacherCreate):
    connection = get_connection()
    cursor = connection.cursor()
    query = """insert into teacher(name, email,subject) value(%s, %s, %s)"""
    values =(data.name, data.email, data.subject)
    cursor.execute(query, values)
    connection.commit()
    teacher_id = cursor.lastrowid
    cursor.close()
    return{
            "result": "hello",
            "id":teacher_id
        }

@app.get("/teachers")
def get_teachers():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM teacher")
    teacher = cursor.fetchall()
    cursor.close()
    return teacher

@app.get("/teachers/{teacher_id}")
def get_student(teacher_id: int):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM teacher WHERE id = %s",
        (teacher_id,)
    )

    teacher = cursor.fetchone()
    cursor.close()

    if teacher is None:
        return {"error": "Student not found"}
    
    return teacher
@app.put("/teacher/{teacher_id}")
def update_teacher(teacher_id:int, data:TeacherCreate):
    connection = get_connection()
    cursor = connection.cursor()
    query = """update teacher set name = %s, email = %s, subject = %s where id = %s"""  
    values = (
        data.name,
        data.email,
        data.subject,
        teacher_id)
    cursor.execute(query,values)
    connection.commit()
    updated_rows = cursor.rowcount
    cursor.close()
    if updated_rows == 0:
        return {"error": "teacher not found"}
    
    return {"message": "teacher updated successfully"}

@app.delete("/teachers/{teacher_id}")
def delete_student(teacher_id: int):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "DELETE FROM teacher WHERE id = %s",
        (teacher_id,)
    )

    connection.commit()

    deleted_rows = cursor.rowcount
    cursor.close()

    if deleted_rows == 0:
        return {"error": "teacher not found"}

    return {"message": "teacher deleted successfully"}