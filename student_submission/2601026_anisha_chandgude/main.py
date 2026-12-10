from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def greet():
    return {
        "result":"Everything is fine"
    }

@app.post("/add")
def add(a:int,b:int):
    return {
        "result":a+b
    }
@app.post("/sub")
def sub(a:int,b:int):
    return {
        "result":a-b
    }

@app.post("/mul")
def mul(a:int,b:int):
    return {
        "result":a*b
    }

@app.post("/div")
def div(a:int,b:int):
    return {
        "result":a/b
    }