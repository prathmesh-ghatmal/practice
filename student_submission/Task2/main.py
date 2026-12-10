from fastapi import FastAPI
from pydantic import BaseModel ,EmailStr
app = FastAPI()

class StudentCreate(BaseModel):
    name:str
    email:EmailStr
    course:str

@app.get("/")
def greet():
    return {
        "result": "Welcome to Task 2"
    }

