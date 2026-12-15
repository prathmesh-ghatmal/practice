from fastapi import FastAPI,HTTPException
from pydantic import BaseModel, EmailStr
import mysql.connector

class UserLogin(BaseModel):
    email: EmailStr
    password: str

app=FastAPI()

@app.post("/register")
def student(data: UserLogin):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="sql@7314",
        database="register"
    )
    cursor = connection.cursor()

    query = """
    INSERT INTO register (email, password)
    VALUES (%s, %s)
    """
    values = ( data.email, data.password)
    cursor.execute(query, values)

    connection.commit()
   

    return {
        "message": "registered successfully",
        "fields":data.email+" "+data.password
    }

@app.post("/login")
def student(data: UserLogin):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="sql@7314",
        database="register"
    )
    cursor = connection.cursor(dictionary=True)
    query="""SELECT * FROM register
    WHERE "email"=%s and "password"=%s
    """
    values=(data.email,data.password)
    cursor.execute(query, values)

    user=cursor.fetchone()

    cursor.close()
    connection.close()

    if not user:
        raise HTTPException(status_code=401, detail="Invalid email or password")

    return {
        "message": "Login successful",
        "email": user["email"]
    }


