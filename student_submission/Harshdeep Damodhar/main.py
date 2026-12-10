
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }

@app.get("/add")
def addition(a: int, b: int):
    return {
        "result": a + b
    }

@app.get("/sub")
def subtraction(a: int, b: int):
    return {
        "result": a - b
    }

@app.get("/mul")
def multiplication(a: int, b: int):
    return {
        "result": a * b
    }

@app.get("/div")
def division(a: int, b: int):
    return {
        "result": a / b
    }
