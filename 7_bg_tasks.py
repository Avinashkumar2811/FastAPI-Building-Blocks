#Ye un heavy tasks ko run karta hai jo response dene ke baad background me complete hote hain.
#Background Tasks are operations that continue running 
#even after the request–response cycle is completed.

"""This means:
The client gets the response immediately
But the heavy or time-consuming task keeps running in the background

Perfect for:
Sending emails
Writing logs
Long-running processing
Notifications
Analytics
Database clean-up"""

"""
Example:
User → /send-email  
Response turant → "Email scheduled!"  
Actual email background me send hoga.
"""

#Analogy:
"""
Pizza Order:
You: "1 Pizza"
Shop: "Order received!"
Pizza is cooking in background.

Background Task = Pizza cooking
"""

from fastapi import FastAPI, BackgroundTasks

app = FastAPI()

# Ye function background me chalega
def send_email_background(email: str, message: str):
    with open("email_logs.txt", "a") as f:
        f.write(f"Email sent to {email}: {message}\n")

@app.post("/send-email/")
def send_email(email: str, background_tasks: BackgroundTasks):
    # Background task add kar diya
    background_tasks.add_task(send_email_background, email, "Welcome to our platform!")

    return {"message": "Email scheduled! It will be sent in background."}
