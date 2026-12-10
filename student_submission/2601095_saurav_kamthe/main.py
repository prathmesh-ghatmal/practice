from fastapi import FastAPI

app=FastAPI()

@app.get("/home")
def home():
    return {
        "message":"hello"
        }

@app.post("/addition")
def add(num1:int,num2:int):
    return {
        "result":num1+num2
    }

@app.post("/substraction")
def sub(num1:int,num2:int):
    return{
        "result":num1-num2
    }

@app.post("/multiplication")
def mul(num1:int,num2:int):
    return{
        "result":num1*num2
    }

@app.post("division")
def div(num1:int,num2:int):
    return{
        "result":num1/num2
    }
