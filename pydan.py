from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

#model bna ke post kro and get se dekh bhi lo- 

class Product(BaseModel):
    name:str
    price:int

ans=[]

@app.post("/product")
def add_product(product: Product):
    ans.append(product.dict())    # store as dict (important!)
    return {"message": "Product added", "data": ans}

@app.get("/item")
def item_list():
    return {"success": True, "items": ans}