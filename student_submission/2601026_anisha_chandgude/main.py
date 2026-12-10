from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

class calcinput(BaseModel):
    a:int
    b:int

@app.get("/")
def greet():
    return {
        "result":"Everything is fine"
    }

@app.post("/add")
def add(data:calcinput):
    return {
        "result":data.a+data.b
    }
@app.post("/sub")
def sub(data:calcinput):
    return {
        "result":data.a-data.b
    }

@app.post("/mul")
def mul(data:calcinput):
    return {
        "result":data.a*data.b
    }

@app.post("/div")
def div(data:calcinput):
    return {
        "result":data.a/data.b
    }