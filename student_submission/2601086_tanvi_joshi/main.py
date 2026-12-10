from fastapi import FastAPI 

app=FastAPI()
@app.post("/add")
def add(num1:int, num2:int):
    return{
        "result":num1+num2
    }

@app.post("/subtract")
def subtract(num1:int, num2:int):
    return {
        "result": num1-num2
    }

@app.post("/multiply")
def multiply(num1:int, num2:int):
    return {
        "result": num1*num2
    }


@app.post("/division")
def division(num1:int, num2:int):
    return{
        "result":num1/num2
     }
    
    