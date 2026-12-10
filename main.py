
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

class Calculate(BaseModel):
    def cal_input():
        a:int
        b:int

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "API is running"}


@app.post("/addition")
def addition(num1: int, num2: int):
    return {"result": num1 + num2}


@app.post("/subtraction")
def subtraction(num1: int, num2: int):
    return {"result": num1 - num2}


@app.post("/multiplication")
def multiply(num1: int, num2: int):
    return {"result": num1 * num2}


@app.post("/division")
def division(num1: int, num2: int):
    if num2 == 0:
        raise HTTPException(
            status_code=400,
            detail="Division by zero is not allowed"
        )

    return {"result": num1 / num2}
