from fastapi import FastAPI
from pydantic import BaseModel
from db import get_connection

class UserRegistration(BaseModel):
    name: str
    email: str
    password: str
app=FastAPI()

@app.post("/registration")
def registration(user:UserRegistration):
    connection = get_connection()
    cursor = connection.cursor()
    query = """insert into employee(name, email,password) value(%s, %s, %s)"""

    values =(user.name, user.email, user.password)
    cursor.execute(query, values)
    connection.commit()
    employee_id=cursor.lastrowid
    cursor.close()
    return{
        "result": "registration successfully",
        
    }
    

@app.post("/login")
def login(user: UserRegistration):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    # 2. Execute the SELECT query (fixed spacing around AND)
    query = "SELECT * FROM employee WHERE email = %s AND password = %s"
    cursor.execute(query, (user.email, user.password))

    # 3. Fetch the matching employee record
    employee = cursor.fetchone()

    cursor.close()
    connection.close()
    # if not employee:
    #     raise HTTPException(status_code=401, detail="Invalid email or password")

    return {"result": "login successfully", "employee": employee}