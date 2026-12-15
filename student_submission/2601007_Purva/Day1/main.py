from fastapi import FastAPI

app=FastAPI()

@app.get("/greet")
def test():
    return {
        "message":"server is running"
    }
@app.get("/health")
def health():
    return {
        "message":"health is fine"
    }
@app.post("/health")
def demo(a:int,b:int):
    return {
        "result":a+b
    }