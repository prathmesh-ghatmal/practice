from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def greet():
    return {
        "message":"hello"
    }
    

# Addition
@app.post("/add")
def add(num1: int, num2: int):
    return {"result": num1 + num2}


# Subtraction
@app.post("/sub")
def sub(num1: int, num2: int):
    return {"result": num1 - num2}


# Multiplication
@app.post("/mul")
def mul(num1: float, num2: float):
    return {"result": num1 * num2}


# Division
@app.post("/div")
def div(num1: float, num2: float):
    if num2 == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": num1 / num2}
