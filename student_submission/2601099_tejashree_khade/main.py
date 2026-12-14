from fastapi import FastAPI 
from pydantic import BaseModel

class Calinput(BaseModel):
    num1:int
    num2:int

app=FastAPI()

@app.post("/healthcheck")
def healthcheck():
    return{
        "Message":"Everything is Fine"
    }

@app.post("/add")
def add(data:Calinput):
    return{
        "result":data.num1+data.num2
    }

@app.post("/sub")
def sub(data:Calinput):
    return{
        "result":data.num1-data.num2
    }

@app.post("/mul")
def mul(data:Calinput):
    return{
        "result":data.num1*data.num2
    }

@app.post("/div")
def div(data:Calinput):
    if num2==0:
        return{
            "result":"Zero Divisition Not Allowed"
        }  
    else:
        return{
            "result":data.num1/data.num2

        }