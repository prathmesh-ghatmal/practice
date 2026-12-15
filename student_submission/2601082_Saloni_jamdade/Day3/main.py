from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app=FastAPI()

class studentclass(BaseModel):
    name:str
    email:EmailStr
    cource:str

class login(BaseModel):
    email:EmailStr

connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harry@7016",
    database="fastapiprac"
    )


@app.get("/health")
def health():
    return{
        "message":"health okay"
    }         


@app.post("/register")
def register(data:studentclass):

    cursor=connection.cursor()

    query=f"""
    insert into student(name,email,cource) values(%s,%s,%s)"""

    values=(data.name,data.email,data.cource)

    cursor.execute(query,values)
    connection.commit()


    cursor.close()

    return{
        "output":"updated database",

    }


@app.post("/login")
def login(data:login):
    cursor=connection.cursor()
    query="select * from student where email=%s "
    values=(data.email,)
    cursor.execute(query,values)
    students=cursor.fetchall()
    cursor.close()
    if not students:
        return{
            "message":"not found"
        }
    return{
        "message":"welcome"
    }