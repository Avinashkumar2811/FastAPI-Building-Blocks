#Dependency Injection = function ko data automatically dena without manually calling it.
"""FastAPI automatically:
✔ calls the dependency
✔ runs its logic
✔ returns its output to your endpoint"""


#🧠 Best Analogy
#Dependency → Assistant
#Endpoint → Main Boss
"""Boss bolta hai:
“Assistant, mere liye kuch kaam karke result laao.”
FastAPI = Assistant ko run karta hai → result endpoint ko deta hai.
You don't call the assistant directly, FastAPI calls it."""


from fastapi import FastAPI, Depends

app = FastAPI()

# ---------------- DEPENDENCY ----------------
def get_token():
    token = "secret-token-123"
    print("Dependency chal gaya → Token diya:", token)
    return token

# ---------------- ENDPOINT -----------------
@app.get("/hello")
def hello(token: str = Depends(get_token)):
    return {"msg": "Hello World", "token_used": token}



