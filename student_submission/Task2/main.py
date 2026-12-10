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
@app.post("/students")
def create_student(student: StudentCreate):
    return {
        "message": "Student created successfully",
        "student": {
            "name": student.name,
            "email": student.email,
            "course": student.course
        }
    }

