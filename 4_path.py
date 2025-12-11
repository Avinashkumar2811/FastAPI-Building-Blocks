#Path Parameter wo value hai jo URL ke andar hi hoti hai.
#FastAPI automatically URL me jo value hogi usko function ke argument me daal deta hai.

"""Example URL:
/items/10
Yahan 10 path parameter hai."""

#Analogy (Ghar ka Room Number Analogy)
"""Socho tum kisi flat me ja rahe ho:
/building/101

Building fix hota hai
Room number (101) change hota hai

Path parameter = Room number
Endpoint = Building"""




from fastapi import FastAPI

app = FastAPI()

products = {
    1: {"name": "Laptop", "price": 50000},
    2: {"name": "Mobile", "price": 20000},
    3: {"name": "Headphones", "price": 2000}
}

@app.get("/product/{product_id}")
def get_product(product_id: int):
    # product_id automatically URL se aayega
    item = products.get(product_id)

    if not item:
        return {"error": "Product not found"}

    return {"product_id": product_id, "details": item}


