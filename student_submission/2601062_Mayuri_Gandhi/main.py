from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Numbers(BaseModel):
    num1: int
    num2: int
@app.get("/")
def greet():
    return {
        "result":"fine"
    }

@app.post("/add")
def add(data: Numbers):
    return {
        "result": data.num1 + data.num2
    }

@app.post("/multi")
def multi(data: Numbers):
    return {
        "result": data.num1 * data.num2
    }

@app.post("/sub")
def sub(data: Numbers):
    return {
        "result": data.num1 - data.num2
    }

@app.post("/div")
def div(data: Numbers):
    return {
        "result": data.num1 / data.num2
    }