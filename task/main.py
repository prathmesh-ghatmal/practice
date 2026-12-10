from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

@app.post("/students")
def create_student(student: StudentCreate):
    return {
        "message": "Student details received successfully",
        "student": student
    }