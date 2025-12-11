from fastapi import FastAPI

from pydantic import BaseModel

app= FastAPI()

Documents = [
    {"id": 1, "name": "car"},
    {"id": 2, "name": "bike"},
    {"id": 3, "name": "mobile"},
    {"id": 4, "name": "laptop"},
]

class Document(BaseModel):
    id:int 
    name:str

@app.get("/")
def hello():
    return {"msg":"hello world"}

@app.get("/items")
def show_items(documents=Documents):
    data = documents
    return data

@app.get("/items/{item_id}")
def get_one(item_id:int):
    data = Documents
    for item in data:
        if item["id"] == item_id:
            return item
    return {"error": "Item not found"}

@app.post("/add_item")
def add_items(item: Document):
    new_item = item.dict()     # convert pydantic model to python dict
    Documents.append(new_item)
    return {"msg": "Item added", "data": new_item}

@app.put("/update_item/{item_id}")
def update_item(item_id: int, item: Document):
    for doc in Documents:
        if doc["id"] == item_id:
            doc["id"] = item.id
            doc["name"] = item.name
            return {"msg": "Item updated", "data": doc}
    return {"error": "Item not found"}