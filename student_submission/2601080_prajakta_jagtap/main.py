# to run : uvicorn main:app --reload

# to connect mysql : pip install mysql-connector-python

from fastapi import FastAPI
import mysql.connector

app = FastAPI(title="Student API")

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Root@06",
    database="fastapi_db"
)

cursor = db.cursor()

print("Database Connected Successfully")

# create users table
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    password VARCHAR(100)
)
''')
db.commit()
print("Users table created successfully!")

@app.get("/")
def home():
    return {
        "message": "Welcome to Student API"
    }


@app.post("/register")
def register(name: str, email:str, password:str):

    # insert user details
    cursor.execute(
        "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
        (name, email, password)
    ) 

    db.commit()

    return{
        "message": "Registration Successful",
        "name": name,
        "email": email
    }

# -------------------------------------------------------

# Login API
@app.post("/login")
def login(email: str, password: str):

    # Check empty email
    if email.strip() == "":
        return {"error": "Email cannot be empty"}

    # Check empty password
    if password.strip() == "":
        return {"error": "Password cannot be empty"}

    # Find user using email
    cursor.execute(
        "SELECT * FROM users WHERE email = %s",
        (email,)
    )

    user = cursor.fetchone()

    # Check whether user exists
    if user is None:
        return {"error": "User not found"}

    # check password
    if user[3] != password:
        return {"error": "Incorrect password"}

    # check whether user is already logged in
    if user[4] == 1:
        return {"error": "User is already logged in"}

    # Update login status
    cursor.execute(
        "UPDATE users SET is_logged_in = TRUE WHERE email = %s",
        (email,)
    )

    db.commit()

    return {
        "message": "Login Successful",
        "email": email
    }
