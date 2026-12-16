from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
import mysql.connector
import bcrypt

app = FastAPI()

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="123",
    database="register_usr"
)

class Register(BaseModel):
    name:str
    email:EmailStr
    password:str

class Login(BaseModel):
    email:EmailStr
    password:str

@app.post("/register")
def register(data:Register):
    cursor = connection.cursor()#to execute sql quries

    #hash
    password = data.password.encode('utf-8')#converts string into byts , as bcrypt works with byts not normal string
    hashed_pass = bcrypt.hashpw(
        password,
        bcrypt.gensalt()#random value added to password bfore hasing to make it secure
    )

    query =""" 
    INSERT INTO users (name,email,password)
    VALUES(%s,%s,%s)
    """

    values = (
        data.name,
        data.email,
        hashed_pass.decode('utf-8')
    )

    cursor.execute(query,values)
    connection.commit()

    cursor.close()
    return{
        "message":"user registered successufully"
    }

@app.post("/login")
def login(data:Login):
    cursor = connection.cursor()

    query = """ 
    SELECT * FROM users
    WHERE email = %s
    """
    values = (data.email,)

    cursor.execute(query,values)

    result = cursor.fetchone()

    if result:
        password = data.password.encode('utf-8')

        hashed_pass = result[3].encode('utf-8')
        if bcrypt.checkpw(password,hashed_pass):
            return{
                "message":"login successfully"
            }
    else:
        return {
            "message": "Email not found"
        }
