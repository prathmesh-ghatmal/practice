from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app=FastAPI()

class studentClass(BaseModel):
    name:str
    email:EmailStr
    cource:str

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harry@7016",
    database="fastapiprac"
    )

@app.get("/")
def home():
    return{
        "message":"hello saloni"
    }

@app.post("/insert")
def insert(data:studentClass):

    cursor=connection.cursor()

    query="""
    insert into student(name,email,cource) values(%s,%s,%s)"""

    values=(data.name,data.email,data.cource)

    cursor.execute(query,values)
    connection.commit()

    student_id = cursor.lastrowid
    cursor.close()

    return{
        "output":"updated database",
        "id":student_id
    }

@app.get("/students")
def students():
    cursor=connection.cursor()
    cursor.execute("select * from student")
    students=cursor.fetchall()
    cursor.close()
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):

    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM student WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()
    cursor.close()

    if student is None:
        return {"error": "Student not found"}

    return student

@app.put("/students/{student_id}")
def update_student(student_id: int, student: studentClass):

    cursor = connection.cursor()

    query = """
    UPDATE student
    SET name = %s, email = %s, cource = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.cource,
        student_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated_rows = cursor.rowcount
    cursor.close()

    if updated_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student updated successfully"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM student WHERE id = %s",
        (student_id,)
    )

    connection.commit()

    deleted_rows = cursor.rowcount
    cursor.close()

    if deleted_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student deleted successfully"}