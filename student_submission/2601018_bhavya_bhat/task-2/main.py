
import sys
import os

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db import connection

app = FastAPI()

class Input(BaseModel):
    name: str
    email: EmailStr
    course: str

@app.post("/insert")
def insert(data: Input):

    cursor = connection.cursor()

    query = "INSERT INTO students (name, email, course) VALUES (%s, %s, %s)"

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()

    cursor.close()

    return {"message": "Data inserted successfully"}
