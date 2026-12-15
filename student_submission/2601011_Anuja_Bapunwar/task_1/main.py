from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_headers=["*"],allow_methods=["*"])

class CalculatorInput(BaseModel):
    num1:int
    num2:int

@app.post("/add")
def add(data:CalculatorInput):
    return{
        "result":data.num1+data.num2
    }

@app.post("/sub")
def sub(data:CalculatorInput):
    return{
        "result":data.num1-data.num2
    }

@app.post("/mul")
def mul(data:CalculatorInput):
    return{
        "result":data.num1*data.num2
    }

@app.post("/div")
def div(data:CalculatorInput):
    try: 
        return{
            "result":data.num1//data.num2
        }
    except ZeroDivisionError as e:
        print("Cannot Divide by zero",e)