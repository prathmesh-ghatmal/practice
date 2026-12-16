
from fastapi import FastAPI, HTTPException
from pydantic import EmailStr, BaseModel
import mysql.connector

app = FastAPI()

class Login_data(BaseModel):
    name: str
    email: EmailStr
    password: str

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="queens",
        database="login"
    )

# REGISTER API
@app.post("/register")
def register(data: Login_data):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT id FROM users WHERE email = %s",
            (data.email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

        query = """
        INSERT INTO users(name, email, password)
        VALUES(%s, %s, %s)
        """

        values = (data.name, data.email, data.password)

        cursor.execute(query, values)
        connection.commit()

        return {
            "message": "Student inserted successfully",
            "name": data.name,
            "email": data.email
        }

    finally:
        cursor.close()
        connection.close()

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# LOGIN API
@app.post("/login")
def login(data: LoginRequest):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        query = """
        SELECT id, name, email, password, logged_in
        FROM users
        WHERE email = %s
        """

        cursor.execute(query, (str(data.email),))
        user = cursor.fetchone()

        if user is None:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        if user[3] != data.password:
            raise HTTPException(
                status_code=401,
                detail="Invalid password"
            )

        if user[4] == 1:
            raise HTTPException(
                status_code=409,
                detail="User is already logged in"
            )

        cursor.execute(
            "UPDATE users SET logged_in = 1 WHERE id = %s",
            (user[0],)
        )

        connection.commit()

        return {
            "message": "Login successful",
            "id": user[0],
            "name": user[1],
            "email": user[2]
        }

    finally:
        cursor.close()
        connection.close()