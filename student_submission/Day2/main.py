from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel, EmailStr


app = FastAPI()

connection = mysql.connector.connect(
    host = "Localhost",
    user = "sahil",
    password = "",
    database = "api_db"
)


class StudentCreate(BaseModel):
    name:str
    Email:EmailStr
    course:str
    
@app.post("/health")
def health(data :StudentCreate):

    cursor = connection.cursor()

    query= """
        Insert into Students (Stud_name, email, course)
        Values(%s, %s, %s)
        """
    values = (data.name, data.Email, data.course)

    cursor.execute(query, values)
    connection.commit()

    return 'This is excecuted Successfully'