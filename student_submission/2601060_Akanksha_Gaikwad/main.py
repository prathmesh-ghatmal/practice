
from fastapi import FastAPI

app = FastAPI()

@app.post("/")
def home():
    return {"Welcome to FastAPI"}


@app.post("/health")
def health():
    return {"Application is running"}


@app.post("/add")
def add(a: int, b: int):
    return {"addition": a + b}


@app.post("/mul")
def mul(a: int, b: int):
    return {"multiplication": a * b}


@app.post("/sub")
def mul(a: int, b: int):
    return {"multiplication": a - b}


@app.post("/div")
def mul(a: int, b: int):
    return {"Division": a // b}


