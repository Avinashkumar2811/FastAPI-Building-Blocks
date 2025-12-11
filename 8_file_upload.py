#Ye un files ko handle karne ke kaam aata hai jo client upload karta hai.
#FastAPI file uploads ko UploadFile ke through handle karta hai,
#jo large files ko memory me load kiye bina stream karta hai.

"""
This means:
Fast upload support
Works for big files (images, PDFs, videos, CSVs)
Does NOT load entire file in RAM (very efficient)"""

#Perfect for:-
"""Image uploads
Document uploads
Profile pictures
CSV/Excel file processing
Video uploads
"""

"""
Example:
User → /upload-file  
Response turant → "File received!"  
File ka processing background me ya stream se hota hai.
"""

#Analogy:
"""
Courier Package Example:
You give a package (file) to courier.
Courier opens whole box? NO.

He just registers and stores it safely.
Later warehouse team processes it.

UploadFile = Courier  
(File accepted without loading everything into memory)
"""



from fastapi import FastAPI, UploadFile, File

app = FastAPI()

# Single File Upload
@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "File received successfully!"
    }

# Saving uploaded file to server
@app.post("/save-file/")
async def save_file(file: UploadFile = File(...)):
    # File ko disk par save karna
    with open(f"uploads/{file.filename}", "wb") as f:
        content = await file.read()
        f.write(content)

    return {"message": "File saved successfully!"}

# Multiple Files Upload
@app.post("/upload-multiple/")
async def upload_multiple(files: list[UploadFile] = File(...)):
    filenames = [file.filename for file in files]
    return {"uploaded_files": filenames}
