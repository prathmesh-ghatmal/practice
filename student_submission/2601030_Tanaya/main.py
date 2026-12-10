from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello It works"}
@app.get("/sum")
def sum(a, b):
    return f"Addtion of {a} and {b} is {a + b}"

@app.get("/substraction")
def sub(num1: float, num2:float):
    return f"Substraction of {num1} and {num2} is {num1 - num2}"
@app.get("/multiply")
def product(a:float, b:float):
    return f"Product of {a} and {b} is {a * b}"