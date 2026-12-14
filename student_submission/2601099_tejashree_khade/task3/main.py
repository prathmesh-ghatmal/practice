from fastapi import FastAPI 
from pydantic import BaseModel,EmailStr
import mysql.connector

class StudentInfo(BaseModel):
    student_name:str 
    # email:EmailStr #This use for Enter Validate Email
    age:int
    course:str
    city:str

app=FastAPI()


@app.post("/studentinfo")
def studentInfo(data:StudentInfo):
    return{
        "Student Name":data.student_name,
        "Student age":data.age,
        "Course":data.course,
        "City":data.city
    }

#Mysql Connection insert data into table using Fastapi 
@app.post("/studentdata")
def studentdata(data:StudentInfo):

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="clg_db"
    )

    cursor = connection.cursor()

    query = """
    INSERT INTO student(student_name, age, course, city)
    VALUES (%s, %s, %s, %s)
    """

    values = (data.student_name, data.age, data.course, data.city)

    cursor.execute(query, values)

    connection.commit()

    return {"message": "Student Inserted Successfully"}

    
