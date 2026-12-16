from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from db import get_connection
import bcrypt
class UserRegister(BaseModel):
    name: str
    email:EmailStr
    password:str
class UserLogin(BaseModel):
    email:EmailStr
    password:str
app = FastAPI()

@app.post("/registerh")
def register(user: UserRegister):
    connection = get_connection()
    cursor = connection.cursor()
    try:
        query = """insert into Register(name,email,password) value(%s,%s,%s)"""

        hashed_password = bcrypt.hashpw(
        user.password.encode("utf-8"),bcrypt.gensalt())

        values =(user.name,user.email, hashed_password.decode("utf-8"))

        cursor.execute(query, values)
        connection.commit()
        return {"message":"Register successfully"}
    except mysql.connector.IntegrityError:
        connection.rollback()
        raise HTTPException(status_code=404,detail="Email already Registered")
    finally:
        cursor.close()

@app.post("/loginh")
def get_student(user:UserLogin):
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)
    try:   
    
        cursor.execute(
            "SELECT * FROM Register WHERE email = %s",(user.email,)
        )
        student = cursor.fetchone()
        cursor.close()
        
        if student is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
        is_valid = bcrypt.checkpw(
            user.password.encode("utf-8"),
            student["password"].encode("utf-8")
        )

        if not is_valid:
            raise HTTPException(
                status_code=401,
                detail="Invalid password"
            )

        return {"message":"Login successfully"}
    finally:
        cursor.close()