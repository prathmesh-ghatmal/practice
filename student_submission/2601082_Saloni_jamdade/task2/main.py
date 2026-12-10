from fastapi import FastAPI
from pydantic import BaseModel,EmailStr

app=FastAPI()

class studentClass(BaseModel):
    name:str
    email:EmailStr
    cource:str

@app.get("/")
def home():
    return{
        "message":"hello"
    }

@app.post("/insert")
def insert(data:studentClass):
    return{
        "output":data.name+" "+data.email+" "+data.cource
    }