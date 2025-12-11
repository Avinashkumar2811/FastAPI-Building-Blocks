from fastapi import FastAPI

app=FastAPI()

@app.get("/items")
def hello():
    return {"message":"all items are returned here"}

