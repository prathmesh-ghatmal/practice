from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def greet():
    return{
        "result":"Everything is fine"
    }

@app.post("/add")
def add(a:int,b:int):
    return{
        "addition":a+b
    }

@app.post("/subtract")
def subtract(a:int,b:int):
    return{
        "subtract":a-b
    }

@app.post("/multiplication")
def multiplication(a:int,b:int):
    return{
        "multiplication":a*b
    }

@app.post("/divide")
def divide(a:int,b:int):
    return{
        "divide":a/b
    }