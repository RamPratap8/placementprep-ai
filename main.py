from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class ResumeRequest(BaseModel):
    name: str
    skills: list[str]
    job_role: str


@app.get("/")
def home():
    return {
        "message": "PlacementPrep AI Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "PlacementPrep AI backend is healthy"
    }


@app.get("/resume-info")
def resume_info():
    return {
        "project": "PlacementPrep AI",
        "feature": "AI Resume Analyzer and Interview Question Generator",
        "status": "Resume feature will be added soon"
    }


@app.post("/analyze-resume")
def analyze_resume(resume: ResumeRequest):
    return {
        "candidate_name": resume.name,
        "target_role": resume.job_role,
        "skills_found": resume.skills,
        "message": "Resume data received successfully"
    }