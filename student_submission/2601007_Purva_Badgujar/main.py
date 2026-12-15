from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def greet():
    return{
        "result":"Hello Everyone!!"
    }
@app.post("/add")
def add(a:int,b:int):
    return{
        "addition":a+b
    
    }
@app.post("/sub")
def sub(a:int,b:int):
    return{
        "subtraction":a-b
    
    }
    
    
@app.post("/mul")
def mul(a:int,b:int):
    return{
        "multiplication":a*b
    
    }
@app.post("/div")
def div(a:int,b:int):
    return{
        "division":a/b
    
    }