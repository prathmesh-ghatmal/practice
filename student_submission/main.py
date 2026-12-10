from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def greet():
    return {
        "result":"Hello"
    }

@app.get("/add")
def add(a=5,b=6):
    return{
        "addition:":a+b
    }

@app.get("\sub")
def sub(a=6,b=7):
    return{
        "subtraction:":a-b
    }

@app.get("\mul")
def mul(a=8,b=1):
    return{
        "multiplication":a*b
    }

@app.get("\div")
def div(a=3,b=5):
    return{
        "division":a/b
    }