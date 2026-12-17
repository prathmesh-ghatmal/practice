from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector
import bcrypt

app=FastAPI()

class register(BaseModel):
    email:EmailStr
    password:str

class login(BaseModel):
    email:EmailStr
    password:str


connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Harry@7016",
    database="email_pass"
)

@app.post("/register")
def register(data:register):
    cursor=connection.cursor()
    hashed_password=bcrypt.hashpw(
        data.password.encode('utf-8'),
        bcrypt.gensalt()
        )

    query="""
    insert into login_signup(name,password)value(%s)"""

    values=(
        data.email,
        hashed_password.endcode('utf-8'))
    cursor.execute(query,values)
    connection.commit()
    cursor.close()
    return{
        "message":"succesful"
    }


@app.post("/login")
def login(data:login):
    cursor=connection.cursor()
    query="""
    select password from login_signup where name=%s"""
    values=(data.email,)
    cursor.execute(query,values)
    students=cursor.fetchone()
    cursor.close()
    if not students:
        return{
            "message":"not registered"
        }
    stored_pass=students[0]
    if bcrypt.checkpw(
        data.password.encode('utf-8'),
        stored_pass.encode('utf-8')
    ):
        return{
            "message":"wrong password"
        }
    return{
        "message":"correct password"
    }

