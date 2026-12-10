
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Everything is fine"}

@app.post("/addition")
def add(a: int, b: int):
    return {
        "num1": a,
        "num2": b,
        "result": a + b,
        "message": "Addition successfully Done!!"
    }


@app.post("/subtraction")
def subtract(a:int,b:int):
    return{
        "num1":a,
        "num2":b,
        "result":a-b,
        "message":"Subtraction done successfully"
}

@app.post("/multiplication")
def Multiply(a:int,b:int):
    return{
        "num1":a,
        "num2":b,
        "result":a*b
    }

    


@app.post("/division")
def divide(a: int, b: int):

    if b == 0:
        return {
            "error": "Division by Zero Error"
        }

    else:
        return {
            "result": a / b
        }

    
