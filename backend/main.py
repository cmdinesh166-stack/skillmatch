from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.matcher import recommend
from backend.skills import SKILLS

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