from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector


app=FastAPI()

class Student(BaseModel):
    id:int
    name:str
    email:EmailStr
    course:str


@app.post("/insert")
def insert(data:Student):

    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="mydb"
    )

    cursor=connection.cursor()
    q="insert into Student(id,name,email,course) values(%s,%s,%s,%s)"
    cursor.execute(q,(data.id,data.name,data.email,data.course))

    connection.commit()
    cursor.close()
    connection.close()

    return{
        "message":"inserted data"
    }

@app.get("/read")
def read():

    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="mydb"
    )

    cursor=connection.cursor()
    cursor.execute("select * from student")

    res=cursor.fetchall()
    cursor.close()
    connection.close()
    return{
        "data":res
    }

@app.get("/")
def home():
    return{
        "message":"this is home page"
    }

