#CORS = Cross-Origin Resource Sharing
"""Bohot simple words me:
CORS browser ko batata hai ki kaunsa frontend (website) kis backend API ko access kar sakta hai.
Agar origin allowed nahi hai → browser request ko block kar deta hai."""

#🧠 BEST Analogy (Day-to-day)
"""Your backend API = tumhara ghar
Frontend website (React/Angular) = mehmaan
Browser = security guard
CORS = Guest List (kaun allowed hai, kaun nahi)"""

#Agar guest list me naam nahi:
#Security guard bolega: “❌ Access Denied”

#Agar guest list me naam hai:
#“✅ Aap andar aa sakte ho.”

"""Yahi CORS karta hai!
Browser backend ko request tabhi jaane deta hai jab tumne explicitly allow kiya ho."""



from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ----------- CORS ALLOW LIST (Guest List) -----------
origins = [
    "http://localhost:3000",   # React Frontend
    "http://127.0.0.1:3000",
    "*"                        # Allow ALL (use in development only)
]

# ----------- ENABLE CORS MIDDLEWARE -----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,        # Kaun kaun allowed hai
    allow_credentials=True,       # Cookies / Sessions allowed?
    allow_methods=["*"],          # GET / POST / PUT / DELETE — all allowed
    allow_headers=["*"],          # Custom headers allowed
)

# --------------- SAMPLE ENDPOINTS --------------------
@app.get("/hello")
def hello():
    return {"msg": "Hello from FastAPI"}

@app.get("/user")
def user():
    return {"name": "Avinash"}





#📌 Real Example
"""If React frontend (http://localhost:3000) calls your API:
👉 Browser checks CORS
👉 FastAPI returns this header:"""
#Access-Control-Allow-Origin: http://localhost:3000


#Browser says:
#“Good! Allowed origin. Response accept ho gaya.”

#🔥 If origin NOT allowed?
"""Browser rejects with error:
CORS policy: No 'Access-Control-Allow-Origin' header present"""