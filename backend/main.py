from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai_service import analyze_skills

class AnalyzeRequest(BaseModel):
    curriculum: str
    job_description: str

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"message": "CareerGraph AI Backend Running"}


@app.get("/test")
def test():
    return {"message": "API is working"}


@app.post("/analyze-skill-gap")
def skill_gap_analysis(data: dict):
    curriculum_skills = data.get("curriculum_skills", [])
    job_skills = data.get("job_skills", [])

    result = analyze_skill_gap(
        curriculum_skills,
        job_skills
    )

    return result
@app.post("/analyze")
def analyze(request: AnalyzeRequest):
    try:
        result = analyze_skills(
            request.curriculum,
            request.job_description
        )

        return result

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )