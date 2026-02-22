from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from pydantic import BaseModel
import os
import shutil
from src.helper import extract_text_from_resume, groq_llm_analyze
from src.job_api import fetch_linked_jobs, fetch_indeed_jobs
import uvicorn

app = FastAPI(title="AI Job Recommender API")

# Mount static files
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_index():
    return FileResponse("frontend/index.html")

@app.post("/api/analyze")
async def analyze_resume(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    # Save temp file
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Step 1: Extract text
        resume_text = extract_text_from_resume(temp_path)
        
        if not resume_text:
            raise HTTPException(status_code=500, detail="Failed to extract text from PDF")

        # Step 2: Parallel Analysis (Simulated sequential for stability)
        summary = groq_llm_analyze(resume_text, "Summarize this resume, highlight the key skills, education and experience")
        skills_analysis = groq_llm_analyze(resume_text, "Analyze the resume and highlight the missing skills, certifications and experience needed for better job opportunities")
        roadmap = groq_llm_analyze(resume_text, "Based on the resume, suggest a future roadmap to improve this person's career prospects (skills to learn, certification needed, industry exposure)")

        # Step 3: Job Recommendations
        job_title_query = groq_llm_analyze(resume_text, "Extract the most relevant job title this person should search for. Return ONLY the job title, nothing else.")
        search_query = job_title_query.strip().replace('"', '')

        linked_jobs = fetch_linked_jobs(search_query, location="Pakistan", rows=5)
        indeed_jobs = fetch_indeed_jobs(search_query, location="Pakistan", rows=5)

        return {
            "success": True,
            "analysis": {
                "summary": summary,
                "skills": skills_analysis,
                "roadmap": roadmap
            },
            "jobs": {
                "search_query": search_query,
                "linkedin": linked_jobs,
                "indeed": indeed_jobs
            }
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
