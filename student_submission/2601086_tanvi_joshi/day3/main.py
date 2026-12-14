from fastapi import FastAPI

app=FastAPI()
@app.get("/health")
def health():
    return{
        "result":"I am fine"
    }

@app.post("/read")
