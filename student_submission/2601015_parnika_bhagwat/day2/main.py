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

@app.put("/update")
def put(id:int,name:str):

    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="mydb"
    )

    cursor=connection.cursor()

    q="update Student set name=%s where id=%s "
    cursor.execute(q,(name,id))
    connection.commit()
    cursor.close()
    connection.close()

    return{
        "message":"updated successfully"
    }

@app.delete("/delete")
def delete(id:int):

    con=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="mydb"
    )

    cursor=con.cursor()
    q="delete from Student where id=%s"
    cursor.execute(q,(id,))
    con.commit()
    cursor.close()
    con.close()
    return{
        "message":"deleted record"
    }

@app.get("/")
def home():
    return{
        "message":"this is home page"
    }

