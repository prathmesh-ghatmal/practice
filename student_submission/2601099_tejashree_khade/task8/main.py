
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from mysql import connector
import bcrypt

app = FastAPI()

# Database Connection
connection = connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="clg_db"
)

cursor = connection.cursor()

print("Database Connected Successfully")


# Register Model
class Register(BaseModel):
    name: str
    email: EmailStr
    password: str


# Login Model
class Login(BaseModel):
    email: EmailStr
    password: str


# Register API
@app.post("/register")
def register(user: Register):

    # Convert password into bytes
    password_bytes = user.password.encode("utf-8")

    # Generate hashed password
    hashed_password = bcrypt.hashpw(
        password_bytes,
        bcrypt.gensalt()
    )

    # Insert user into MySQL
    cursor.execute(
        "INSERT INTO users(name, email, password) VALUES(%s, %s, %s)",
        (user.name, user.email, hashed_password.decode("utf-8"))
    )

    connection.commit()

    return {
        "message": "Register Successfully"
    }


# Login API
@app.post("/login")
def login(user: Login):

    cursor.execute(
        "SELECT name, email, password FROM users WHERE email = %s",
        (user.email,)
    )

    result = cursor.fetchone()

    if result is None:
        return {
            "message": "User Not Found"
        }

    # Fetch hashed password from database
    stored_password = result[2]

    # Convert passwords into bytes
    password_bytes = user.password.encode("utf-8")
    stored_password_bytes = stored_password.encode("utf-8")

    # Verify password
    if bcrypt.checkpw(password_bytes, stored_password_bytes):

        return {
            "message": "Login Successful",
            "name": result[0],
            "email": result[1],
            "hashed_password": stored_password
        }

    return {
        "message": "Invalid Password"
    }