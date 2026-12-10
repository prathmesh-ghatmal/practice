from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {
        "message": "Everything is Fine"
    }

@app.post("/add")
def addition(a:int ,b:int):
    return {
        "result": a + b
    }

@app.post("/subtract")
def addition(a:int ,b:int):
    return {
        "result": a - b
    }

@app.post("/multiply")
def addition(a:int ,b:int):
    return {
        "result": a * b
    }

@app.post("/division")
def addition(a:int ,b:int):
    if b == 0:
        return{
            "result": "ERROR: ZeroDivisionError"
        }
    else:

        return {
        
        "result": a / b
    }