
from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from mysql import connector
from passlib.context import CryptContext

app = FastAPI()

# Password Hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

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


@app.post("/register")
def register(user: Register):

    cursor.execute(
        "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)",
        (user.name, user.email, user.password)
    )

    connection.commit()

    return {
        "Result": "Register Successfully"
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
        return {"message": "User not found"}

    stored_password = result[2]

    if pwd_context.verify(user.password, stored_password):

        return {
            "message": "Login Successful",
            "name": result[0],
            "email": result[1]
        }

    return {"message": "Invalid Password"}
