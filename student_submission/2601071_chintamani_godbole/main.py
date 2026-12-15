
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Pydantic Model
class Data(BaseModel):
    num1: int
    num2: int

@app.get("/health")
def health():
    return {"status": "API is running"}

@app.post("/addition")
def addition(numbers: Data):
    return {"result": numbers.num1 + numbers.num2}

@app.post("/subtraction")
def subtraction(numbers: Data):
    return {"result": numbers.num1 - numbers.num2}

@app.post("/multiply")
def multiply(numbers: Data):
    return {"result": numbers.num1 * numbers.num2}

@app.post("/division")
def division(numbers: Data):
    if numbers.num2 == 0:
        return {"error": "Division by zero not allowed"}

    return {"result": numbers.num1 / numbers.num2}
