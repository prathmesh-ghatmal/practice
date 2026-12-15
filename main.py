from fastapi import FastAPI  # pyright: ignore[reportMissingImports]
import mysql.connector  # pyright:ignore[reportMissingImports]
from pydantic import BaseModel  # pyright: ignore[reportMissingImports]
app = FastAPI()

# api for checking if the api is working or not
@app.get("/")
def greet():
    return {
            "result": "Welcome to Day 03"
        }

# Database connection checking
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="college_db"
)
print("Database connected successfully!!!!")

cursor = connection.cursor()

query = """
INSERT INTO students (name, email, course)
VALUES (%s, %s, %s)
"""

values = ("Nupur", "nupur123@gmail.com", "MCA")

cursor.execute(query, values)

connection.commit()

print("Student inserted successfully")

@app.post("/login")
def login(email: str):
    cursor = connection.cursor()
    query = "SELECT * FROM students WHERE email = %s"
    values = (email,)
    cursor.execute(query, values)
    result = cursor.fetchone()
    cursor.close()
    if result:
        return {
            "message": "Login successful"
        }
    else:
        return {
            "message": "Email does not exist"
        }
