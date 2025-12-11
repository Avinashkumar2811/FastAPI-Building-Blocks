#Middleware is a function that runs before and after every request in your FastAPI application.
"""It can modify the request, modify the response, or perform actions such as:
Logging, Authentication checks, Add/remove headers, Performance monitoring, IP blocking,Request rewriting
"""
#Middleware is like the security checkpoint at a mall.
"""When a person enters a mall:
The guard checks them (runs before request)
After they finish shopping and come out, the guard checks again (runs after request)"""
#Before request → Middleware intercepts
#After response → Middleware intercepts again
"""🧠 FastAPI Middleware Flow
Client → Middleware (before) → Endpoint → Middleware (after) → Client"""



from fastapi import FastAPI, Request
import time

app = FastAPI()

@app.middleware("http")
async def simple_middleware(request: Request, call_next):
    
    # ---------------- BEFORE REQUEST ----------------
    print("Method:", request.method)
    print("URL:", request.url)
    start = time.time()

    # actual route call
    response = await call_next(request)

    # ---------------- AFTER REQUEST -----------------
    duration = time.time() - start
    print("Time Taken:", duration)
    print("Status Code:", response.status_code)

    return response


@app.get("/hello")
def hello():
    return {"msg": "Hello World"}
