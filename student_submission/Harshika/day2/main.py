from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from db import get_connection
class Employee(BaseModel):
    name: str
    email:EmailStr
    dept:str
app=FastAPI()

@app.post("/employee")
def employee(data:Employee):
    
    connection = get_connection()
    cursor = connection.cursor()
    query = """insert into employee(name, email,dept) value(%s, %s, %s)"""

    values =(data.name, data.email, data.dept)
    cursor.execute(query, values)
    connection.commit()
    employee_id=cursor.lastrowid
    cursor.close()
    return{
        "result": "hello",
        "id":employee_id
    }
