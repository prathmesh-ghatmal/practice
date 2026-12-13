
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class cal(BaseModel):
    a:float
    b:float


@app.get("/")
def home():
    return {"message": "This is a basic calculator"}


@app.post("/add")
def addition(data:cal):
    return {"result": data.a+data.b}


@app.post("/sub")
def subtraction(data:cal):
    return {"result": data.a-data.b}


@app.post("/mul")
def multiplication(data:cal):
    return {"result": data.a*data.b}


@app.post("/div")
def division(data:cal):
    if data.b ==0:
        return {"error": "Cannot divide by zero"}
    return {"result": data.a/data.b}
        
