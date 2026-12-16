from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel,EmailStr
import bcrypt

app=FastAPI()

class User(BaseModel):
    name:str
    email:EmailStr
    password:str

@app.post("/register")
def register(data:User):

    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="mydb"
    )

    cursor=connection.cursor()

    q2="select * from users where email=%s"
    cursor.execute(q2,(data.email,))
    res=cursor.fetchone()

    if res:
        cursor.close()
        connection.close()
        return{
            "message":"email already registered"
        }

    else:

        q="insert into users(name,email,password) values(%s,%s,%s)"

        #cursor.execute(q,(data.name,data.email,data.password))
        hashedpass=bcrypt.hashpw(
            data.password.encode('utf-8'),
            bcrypt.gensalt()
        )
        cursor.execute(q,(data.name,data.email,hashedpass.decode('utf-8')))
        connection.commit()
        cursor.close()
        connection.close()
        return{
            "message":"registration successful"
        }


@app.post("/login")
def login(email:EmailStr,password:str):

    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        password="root123",
        database="mydb"
    )

    cursor=connection.cursor()

    q="select * from users where email=%s"
    cursor.execute(q,(email,))

    res=cursor.fetchone()

    connection.close()
    cursor.close()

    if res:
        stored_password=res[3]

        if bcrypt.checkpw(password.encode('utf-8'),stored_password.encode('utf-8')):
            return {
                "message":"login successful"
            }
        else:
            return {
                "message":"login denied"
            }
    else:
        return {
            "message":"login denied"
        }
