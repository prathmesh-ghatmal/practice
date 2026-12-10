from fastapi import FastAPI

app = FastAPI()

@app.get("/")

def home():
    return{
        "result":"Everything works fine"
    }

@app.post("/add")

def addition(a:int, b:int):
    return{
        "result" : a+b
    }

@app.post("/sub")

def addition(a:int, b:int):
    return{
        "result" : a-b
    }

@app.post("/mul")

def addition(a:int, b:int):
    return{
        "result" : a*b
    }

@app.post("/div")

def addition(a:int, b:int):
    try:
        c = a / b

    except:
        return "Zero Division Error"
    
    return{
        "result" : a/b
    }

