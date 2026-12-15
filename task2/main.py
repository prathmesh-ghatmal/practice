from fastapi import FastAPI
from pydantic import BaseModel, EmailStr

app = FastAPI()
@app.post

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

class StudentInfo(BaseModel):
    student_name: str
    age: int
    course: str
    city: str

@app.post("/c")
def student_info(data: StudentInfo):
    return {
        "student_name": data.student_name,
        "age": data.age,
        "course": data.course,
        "city": data.city
    }