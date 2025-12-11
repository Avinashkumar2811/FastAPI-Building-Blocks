from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Product list (simple list of items)
Products = [
    {"name": "Car", "price": 300.50, "count": 5},
    {"name": "Bolero", "price": 800.50, "count": 8},
    {"name": "Bus", "price": 2000.50, "count": 11},
]

class Product(BaseModel):
    name: str
    price: float
    count: int

# GET all items
@app.get("/items")
def get_items():
    return Products

# GET all items
@app.get("/items/{name}")
def get_item(name:str):
    for item in Products:
        if item["name"].lower() == name.lower():
            return item
    return {"message": "Item not found"}

# POST add new item
@app.post("/item")
def add_item(product: Product):
    Products.append(product.dict())
    return Products
