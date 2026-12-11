
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI() #server created

class studentClass(BaseModel):
    name: str
    email: EmailStr
    course: str

@app.get("/")
def home():
    return {
        "message": "hello"
    }

@app.post("/insert")
def insert(data: studentClass):

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="fastapipract"
    )

    cursor = connection.cursor()

    query = """
    INSERT INTO student(name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()
    connection.close()

    return {
        "output": "updated database"
    }


@app.get("/read")
def read():

    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="fastapipract"
    )

    cursor = connection.cursor()

    query = "SELECT * FROM student"

    cursor.execute(query)

    result = cursor.fetchall()

    cursor.close()
    connection.close()

    return {
        "students": result
    }
