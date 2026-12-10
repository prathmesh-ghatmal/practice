from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }
    
@app.post("/add")
def add(a:int,b:int):
    return {
        "message":a+b
    }
    
@app.post("/sub")
def sub(a:int,b:int):
    return {
        "message": a-b
    }
    
@app.post("/mul")
def mul(a:int,b:int):
    return {
        "message": a*b
    }

@app.post("/div")
def div(a:int,b:int):
    return {
        "message": a/b
    }


