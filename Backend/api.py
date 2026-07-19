from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from orchestrator import orchestrator
import shutil
import os
import json

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    return {"message": "Backend Running"}


@app.post("/process/pdf")
async def process_pdf(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = orchestrator(file_path, "pdf")

    return result


@app.post("/process/json")
async def process_json(data: str = Form(...)):
    result = orchestrator(data, "json")
    return result


@app.post("/process/email")
async def process_email(email: str = Form(...)):
    result = orchestrator(email, "email")
    return result