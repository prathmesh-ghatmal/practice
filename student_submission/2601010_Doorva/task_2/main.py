from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def home():
    return {
        "message": "Health is good"
    }
from pydantic import BaseModel, EmailStr

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str