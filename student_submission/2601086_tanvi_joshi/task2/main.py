from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

class StudentCreate(BaseModel):
    sName: str
    email: EmailStr
    course: str

app = FastAPI()

@app.post("/student")
def student(data: StudentCreate):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="sql@7314",
        database="college_db"
    )
    cursor = connection.cursor()

    query = """
    INSERT INTO student (s_id,sName, roll_no)
    VALUES (%s, %s, %s)
    """
    values = (data.s_id, data.sName, data.roll_no)
    cursor.execute(query, values)

    connection.commit()
   

    return {
        "message": "Student inserted successfully",
        "fields":data.s_id+" "+data.sName+" "+data.roll_no
    }

