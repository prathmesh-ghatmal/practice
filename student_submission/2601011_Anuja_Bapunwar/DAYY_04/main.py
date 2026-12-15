from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel, EmailStr

app = FastAPI()


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Root",
        database="studentt"
    )

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str


@app.get("/Welcome")
def home():
    return {
        "message": "Welcome to my first API"
    }


@app.post("/insert")
def insert(data: StudentCreate):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "message": "Student inserted successfully"
    }



@app.post("/login")
def login(user: UserLogin):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
    SELECT * FROM users
    WHERE email = %s AND password = %s
    """

    values = (user.email, user.password)

    cursor.execute(query, values)

    result = cursor.fetchone()

    cursor.close()
    connection.close()

    if result is None:
        return {
            "message": "Invalid email or password"
        }

    return {
        "message": "Login successful",
        "user": result["email"]
    }
