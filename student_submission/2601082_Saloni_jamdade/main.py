from fastapi import FastAPI
from pydantic import BaseModel
# from fastapi.middleware.cors import CORSMiddleware


app=FastAPI()
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"]
# )

class calcinput(BaseModel):
    a:int
    b:int


@app.get("/")
def home():
    return {
        "message": "welcome"
    }

@app.get("/health")
def health():
    return{
        "message":"server health is good"
    }

@app.post("/add")
def add(data:calcinput):
    return{
        "message":data.a+data.b
    }

@app.post("/subtract")
def subtract(data:calcinput):
    return{
        "message":data.a-data.b
    }

@app.post("/divide")
def divide(data:calcinput):
    return{
        "message":data.a / data.b
    }

@app.post("/multiply")
def multiply(data:calcinput):
    return{
        "message":data.a*data.b
    }

