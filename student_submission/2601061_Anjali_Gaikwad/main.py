
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class calcinput(BaseModel):
    a : int
    b : int

@app.get("/")
def home():
    return {"message": "Everything is fine"}

@app.post("/add")
def add (data: calcinput):
    return {
        "num1": data.a,
        "num2": data.b,
        "result": data.a + data.b,
        "message": "Addition successfully Done!!"
    }


@app.post("/sub")
def subtract(data : calcinput):
    return{
        "num1":data.a,
        "num2":data.b,
        "result":data.a-data.b,
        "message":"Subtraction done successfully"
}

@app.post("/mul")
def Multiply(data:calcinput):
    return{
        "num1":data.a,
        "num2":data.b,
        "result":data.a*data.b
    }

    


@app.post("/div")
def divide(data : calcinput):

    if data.b == 0:
        return {
            "error": "Division by Zero Error"
        }

    else:
        return {
            "result": data.a / data.b
        }

    
