from fastapi import FastAPI, HTTPException

app = FastAPI()
@app.get("/")
def read_root():
    return {"Message": "Hello World"}
@app.get("/add")
def add(a: float, b: float):
    return {"operation": "add", "a": a, "b": b, "result": a + b}
@app.get("/sub")
def subtract(a: float, b: float):
    return {"operation": "subtract", "a": a, "b": b, "result": a - b}
@app.get("/multi")
def multiply(a: float, b: float):
    return {"operation": "multiply", "a": a, "b": b, "result": a * b}
@app.get("/divide")
def divide(a: float, b: float):
    return {"operation": "divide", "a": a, "b": b, "result": a / b}