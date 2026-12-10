
from fastapi import FastAPI

app = FastAPI()

# Hello function
@app.get("/")
def hello():
    return {"message": "Hello Vishwa"}


# Addition
@app.get("/add")
def addition(a: float, b: float):
    return {"result": a + b} 


# Subtraction
@app.get("/subtract")
def subtraction(a: float, b: float):
    return {"result": a - b}


# Multiplication
@app.get("/multiply")
def multiplication(a: float, b: float):
    return {"result": a * b}


# Division
@app.get("/divide")
def division(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": a / b}
