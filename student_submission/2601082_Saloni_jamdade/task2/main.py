from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app=FastAPI()

class studentClass(BaseModel):
    name:str
    email:EmailStr
    cource:str

@app.get("/")
def home():
    return{
        "message":"hello"
    }

@app.post("/insert")
def insert(data:studentClass):
    connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harry@7016",
    database="fastapiprac"
    )
    cursor=connection.cursor()

    query="""
    insert into student(name,email,cource) values(%s,%s,%s)"""

    values=(data.name,data.email,data.cource)

    cursor.execute(query,values)
    connection.commit()

    return{
        "output":"updated database"
    }




