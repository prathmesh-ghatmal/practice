from fastapi import FastAPI

app = FastAPI()

@app.get("/ka")
def home():
  return {
    "message":"Hello world"
  }

@app.post("/add")
def add(a:int,b:int):
  return a+b

@app.post("/sub")
def add(a:int,b:int):
  return a-b

@app.post("/mul")
def add(a:int,b:int):
  return a*b

@app.post("/div")
def add(a:int,b:int):
  return a/b

