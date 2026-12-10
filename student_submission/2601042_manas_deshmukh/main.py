from fastapi import FastAPI
app = FastAPI()

@app.get("/health")
def health():
    return {"message": "Everything is fine"}

@app.post("/addition")
def add(num1: int, num2: int):
    result = num1 + num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }

@app.post("/subtraction")
def subtract(num1: int, num2: int):
    result = num1 - num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }

@app.post("/multiplication")
def multiply(num1: int, num2: int):
    result = num1 * num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }

@app.post("/division")
def divide(num1: int, num2: int):
    if num2 == 0:
        return {"error": "Cannot divide by zero"}
    result = num1 / num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }
