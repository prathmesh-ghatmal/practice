
from fastapi import FastAPI
from pydantic import BaseModel
from mysql import connector

app = FastAPI()

# MySQL Database Connection
connection = connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="clg_db"
)

print("Database Connected Successfully")


# Health Check
@app.get("/healthcheck")
def healthcheck():
    return {
        "Message": "Everything is Fine"
    }


# Fetch Previous Student Records
@app.get("/student")
def get_student():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM student")

    student = cursor.fetchall()

    cursor.close()

    return student
