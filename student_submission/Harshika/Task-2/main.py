from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
class StudentCreate(BaseModel):
    name: str
    email:EmailStr
    course:str
app=FastAPI()

@app.post("/student")
def student(data:StudentCreate):
    return{
        "result": data.name+" " +data.email+" "+ data.course
    }
# @app.get("/name")
# def email(data:StudentCreate):
#     return{
#         "result": data.email
#     }
# @app.get("/name")
# def course(data:StudentCreate):
#     return{
#         "result": data.course
#     }

# @app.get("/")
# def greet():
#     return{
#         "result":"everything looks good"
#     }