from fastapi import FastAPI, UploadFile, File, Form
from pydantic import BaseModel
from typing import List
import os
import shutil

from service.matcher import rank_resumes
from utils.pdf_parser import extract_text_from_pdf

# -------------------------------------------------
# App initialization
# -------------------------------------------------

app = FastAPI(title="AI Resume Matcher")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# -------------------------------------------------
# Existing JSON-based API (kept for flexibility)
# -------------------------------------------------

class Resume(BaseModel):
    name: str
    text: str
    experience: float


class MatchRequest(BaseModel):
    job_description: str
    required_experience: float
    resumes: List[Resume]


@app.post("/match")
def match_resumes(request: MatchRequest):
    results = rank_resumes(
        resumes=[r.dict() for r in request.resumes],
        job_description=request.job_description,
        required_experience=request.required_experience
    )
    return {"results": results}


# -------------------------------------------------
# PDF Upload Endpoint (preview only)
# -------------------------------------------------

@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF files are supported"}

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_text = extract_text_from_pdf(file_path)

    return {
        "filename": file.filename,
        "extracted_text_preview": extracted_text[:500]
    }


# -------------------------------------------------
# 🔥 FULL END-TO-END ANALYSIS (PDF → MATCHER)
# -------------------------------------------------

@app.post("/analyze-resume")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    required_experience: float = Form(...)
):
    # 1️⃣ Validate PDF
    if not resume.filename.endswith(".pdf"):
        return {"error": "Only PDF files are supported"}

    # 2️⃣ Save PDF temporarily
    file_path = os.path.join(UPLOAD_DIR, resume.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    # 3️⃣ Extract text
    resume_text = extract_text_from_pdf(file_path)

    if not resume_text.strip():
        return {"error": "Could not extract text from PDF"}

    # 4️⃣ Wrap extracted text into matcher-compatible format
    resume_data = [{
        "name": resume.filename,
        "text": resume_text,
        "experience": required_experience
    }]

    # 5️⃣ Call ML matcher
    results = rank_resumes(
        resumes=resume_data,
        job_description=job_description,
        required_experience=required_experience
    )

    # 6️⃣ Return final analysis
    return {
        "resume": resume.filename,
        "analysis": results[0]
    }
