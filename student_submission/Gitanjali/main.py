
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Calculator API"}

@app.post("/add")
def addition(a: int, b: int):
    return {"result": a + b}

@app.post("/sub")
def subtraction(a: int, b: int):
    return {"result": a - b}

@app.post("/mul")
def multiplication(a: int, b: int):
    return {"result": a * b}

@app.post("/div")
def division(a: int, b: int):
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": a / b}
