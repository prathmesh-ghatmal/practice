from fastapi import FastAPI
import mysql.connector
from pydantic import BaseModel, EmailStr

app = FastAPI()


connection = mysql.connector.connect(
    host = "Localhost",
    user = "sahil",
    password = "7876",
    database = "api_db"
)

class Registration(BaseModel):
    Stud_name:str
    email:EmailStr
    passw:str

@app.post("/registration")
def registration(data:Registration):
    cursor = connection.cursor()


    query = """
        INSERT INTO regis (Stud_name, email, passw)
        VALUES (%s, %s, %s)
    """
    values = (data.Stud_name, data.email, data.passw)

    cursor.execute(query, values)
    connection.commit()

    return "This is executed Successfully"

class Login(BaseModel):
    email: EmailStr
    passw: str


@app.post("/login")
def login(data: Login):

    cursor = connection.cursor()

    query = """
        SELECT * FROM regis
        WHERE email = %s AND passw = %s
    """

    values = (data.email, data.passw)
    cursor.execute(query, values)
    result = cursor.fetchone()

    if result:
        return "Login Successful"
    else:
        return "Invalid Email or Password"