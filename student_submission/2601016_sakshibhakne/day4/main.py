from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123",
    database="register_usr"
    )

class Register(BaseModel):
    name:str
    email:EmailStr
    password:str

class Login(BaseModel):
    email: EmailStr
    password: str

@app.post("/register")
def register(data:Register):
    cursor = connection.cursor()

    query = """
    INSERT INTO users (name,email,password)
    VALUES (%s,%s,%s)
    """
    values = (
        data.name,
        data.email,
        data.password
    )
    cursor.execute(query,values)
    connection.commit()

    cursor.close()

    return{
        "message":"user registered successfully"
    }


@app.post("/login")
def login(data:Login):
    cursor = connection.cursor()

    query = """ 
    SELECT * FROM users
    WHERE email = %s AND password = %s
"""
    VALUES = (
        data.email,
        data.password
    )

    cursor.execute(query,VALUES)
    result = cursor.fetchone()
    cursor.close()

    if result:
        return{
            "message":"login successful"
        }
    else:
        return{
            "message":"invalid email or password"
        }