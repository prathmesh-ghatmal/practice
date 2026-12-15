from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from db import get_connection
class UserRegister(BaseModel):
    name: str
    email:EmailStr
    password:str
app = FastAPI()

@app.post("/register")
def register(user: UserRegister):
    connection = get_connection()
    cursor = connection.cursor()
    query = """insert into Register(name,email,password) value(%s,%s,%s)"""
    values =(user.name,user.email, user.password)
    cursor.execute(query, values)
    connection.commit()
    cursor.close()
    return {"message":"Register successfully"}

@app.post("/login")
def get_student(user:UserRegister):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    cursor.execute(
        "SELECT * FROM Register WHERE email = %s and password = %s",(user.email,user.password,)
    )
    student = cursor.fetchone()
    cursor.close()
    if student is None:
        return {"error": "Student is not available"}
    return {"message":"Login successfully"}