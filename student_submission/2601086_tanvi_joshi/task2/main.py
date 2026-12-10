from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

class StudentCreate(BaseModel):
    name:str 
    email:EmailStr 
    course:str 
app=FastAPI()
@app.post("/student")
def student(data:StudentCreate):
    return {
        "fields are": data.name+" "+data.email+" "+data.course       
        
            }

