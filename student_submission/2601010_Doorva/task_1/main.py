
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import get_connection
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def home():
    return {"message": "Health is good"}

@app.get("/add")
def addition(a: float, b: float):
    return {"result": a + b}

@app.get("/sub")
def subtraction(a: float, b: float):
    return {"result": a - b}

@app.get("/mul")
def multiplication(a: float, b: float):
    return {"result": a * b}

@app.get("/div")
def division(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": a / b}
@app.post("/students")
def insert_student(name: str, email: str, course: str):

    connection = get_connection()
    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (name, email, course)

    cursor.execute(query, values)

    connection.commit()

    cursor.close()
    connection.close()

    return {"message": "Student inserted successfully"}