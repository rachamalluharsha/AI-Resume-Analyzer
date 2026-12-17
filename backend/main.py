
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from resume_parser import extract_resume_text
from skill_extractor import extract_skills, get_all_skills
from matching_engine import analyze_resume_match
from ai_recommendations import generate_recommendations

import tempfile
import os


# Initialize FastAPI
app = FastAPI(
    title="AI Resume Analyzer API",
    description="AI-powered Resume Analysis and Job Matching System",
    version="1.0.0"
)


# Allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "https://ai-resume-analyzer-nu-umber.vercel.app"
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer API is running!",
        "status": "success"
    }


@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    allowed_extensions = [".pdf", ".docx"]

    filename = resume.filename or ""
    extension = os.path.splitext(filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX resumes are supported."
        )

    if not job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    file_content = await resume.read()

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded resume is empty."
        )

    if len(file_content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Resume file must be smaller than 5 MB."
        )

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False
        ) as temp_file:

            temp_file.write(file_content)
            temp_path = temp_file.name

        # Extract resume text
        resume_text = extract_resume_text(temp_path)

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the resume."
            )

        # Extract candidate skills
        extracted_skills = extract_skills(resume_text)

        # Calculate AI match score
        match_result = analyze_resume_match(
            resume_text,
            job_description
        )

        # Generate recommendations
        recommendation_result = generate_recommendations(
            resume_text,
            job_description
        )

        return {
            "success": True,
            "filename": filename,
            "match_score": match_result["match_score"],
            "match_status": match_result["status"],
            "extracted_skills": extracted_skills,
            "all_skills": get_all_skills(extracted_skills),
            "skill_analysis": recommendation_result["skill_analysis"],
            "recommendations": recommendation_result["recommendations"]
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {str(error)}"
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


