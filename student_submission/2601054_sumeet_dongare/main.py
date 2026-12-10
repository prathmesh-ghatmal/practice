from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class CalculatorInput(BaseModel):
    num1: float
    num2: float

@app.post("/add")
def add(data: CalculatorInput):
    return {"result": data.num1 + data.num2}

@app.post("/subtract")
def minus(data: CalculatorInput):
    return {"result": data.num1 - data.num2}

@app.post("/multiply")
def mult(data: CalculatorInput):
    return {"res": data.num1 * data.num2}

@app.post("/divide")
def divide(data: CalculatorInput):
    if data.num2 == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": data.num1 / data.num2}