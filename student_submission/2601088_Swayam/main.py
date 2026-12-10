from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/health")
def health():
    return {"message": "Everything is fine"}


@app.post("/addition")
def add(num1: int, num2: int):
    result = num1 + num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }


@app.post("/subtraction")
def subtract(num1: int, num2: int):
    result = num1 - num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }


@app.post("/multiplication")
def multiply(num1: int, num2: int):
    result = num1 * num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }


@app.post("/division")
def divide(num1: int, num2: int):
    if num2 == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    result = num1 / num2
    return {
        "num1": num1,
        "num2": num2,
        "result": result
    }


# This part starts the server when you run: py main.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)