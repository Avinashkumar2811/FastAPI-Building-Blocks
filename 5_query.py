#Query parameters URL ke end me ? ke baad aate hain, aur ye optional hote hain.

#Example:
#/products?category=mobile&limit=10

"""yahan:
category = mobile
limit = 10
Ye query parameters hain."""

#Analogy (Zomato Filter Example)
"""Socho tum Zomato me restaurant dhund rahe ho:
City fix (path parameter)
Filters change hote hain (query parameter)"""

#Example:
#/restaurants/delhi?rating=4&veg=true

"""Path = delhi (fixed)
Query = rating, veg (filters)
Query parameter = filters."""




from fastapi import FastAPI

app = FastAPI()

@app.get("/search")
def search_products(q: str = None, limit: int = 10):
    """ q = Search keyword
    limit = How many items to show (default=10)
    """

    return {
        "search_keyword": q,
        "limit": limit,
        "msg": "Query parameters received successfully!"
    }





#Open browser:
#http://127.0.0.1:8000/search?q=laptop&limit=5

"""Output:
{
  "search_keyword": "laptop",
  "limit": 5,
  "msg": "Query parameters received successfully!"
}"""