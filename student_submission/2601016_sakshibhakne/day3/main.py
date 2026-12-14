from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector
app = FastAPI()#object

connection = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "123",
    database = "college1"
)

class input(BaseModel):
    name:str
    email:EmailStr

@app.get("/health")
def health():
    return{
        "message" : "Everything is fine"
    }
@app.post("/insert")
def insert(data:input):
    return{
        "result":data.name+" "+data.email+" "
    }
@app.post("/delete")
def delete(name:str):
    return{
        "message":"id deleted",
        "name":name
    }
@app.get("/students")#read
def get_students():
    cursor = connection.cursor(dictionary =True)
    cursor.execute("select*from students")
    students = cursor.fetchall()
    cursor.close()
    return students