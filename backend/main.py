from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.matcher import recommend
from backend.resume import read_resume
from backend.skills import SKILLS, extract_skills

app = FastAPI(title="SkillMatch")
app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])


class StudentInput(BaseModel):
    skills: list[str]
    top_n: int = 5


@app.get("/skills")
def get_skills():
    return SKILLS


@app.post("/recommend")
def get_recommendations(data: StudentInput):
    result = recommend(data.skills, data.top_n)
    return result.to_dict(orient="records")


@app.post("/scan-resume")
async def scan_resume(file: UploadFile = File(...), top_n: int = 5):
    data = await file.read()
    if len(data) > 100 * 1024:
        raise HTTPException(status_code=413, detail="Resume is too large. Maximum size is 100 KB.")
    text = read_resume(file.filename, data)
    found = extract_skills(text)
    if not found:
        return {"skills": [], "recommendations": []}
    result = recommend(found, top_n)
    return {"skills": found, "recommendations": result.to_dict(orient="records")}
