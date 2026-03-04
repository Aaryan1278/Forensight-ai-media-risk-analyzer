from fastapi import FastAPI, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from analyzer import analyze_image

app = FastAPI()

# Enable CORS for Chrome extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Forensight API is running"}

@app.post("/scan")
async def scan(file: UploadFile):
    try:
        contents = await file.read()
        result = analyze_image(contents)
        return result
    except Exception as e:
        return {"error": str(e)}