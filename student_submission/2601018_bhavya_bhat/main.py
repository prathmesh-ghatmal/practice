
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "This is a basic calculator"}


@app.post("/add")
def addition(a: float, b: float):
    return {"result": a + b}


@app.post("/sub")
def subtraction(a: float, b: float):
    return {"result": a - b}


@app.post("/mul")
def multiplication(a: float, b: float):
    return {"result": a * b}


@app.post("/div")
def division(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": a / b}
