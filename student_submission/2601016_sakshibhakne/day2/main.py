from fastapi import FastAPI
from pydantic import BaseModel,EmailStr
app = FastAPI()#object

class input(BaseModel):
    name:str
    email:EmailStr
    address:str

@app.get("/health")
def health():
    return{
        "message" : "Everything is fine"
    }

@app.post("/insert")
def insert(data:input):
    return{
        "result":data.name+" "+data.email+" "+data.address
    }
@app.put("/update/{id}")
def update(id: int, data: input):
    return {
        "id": id,
        "updated_name": data.name,
        "updated_email": data.email,
        "updated_address": data.address
    }