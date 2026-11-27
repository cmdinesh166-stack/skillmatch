import re

SKILLS = [
    "python", "java", "sql", "mysql", "oracle", "r", "scala", "sas",
    "javascript", "machine learning", "deep learning", "nlp",
    "data science", "data analysis", "data analytics", "data mining",
    "data modeling", "data visualization", "data structures",
    "big data", "hadoop", "spark", "hive", "excel", "power bi",
    "tableau", "aws", "azure", "cloud", "linux", "agile",
    "testing", "automation", "business intelligence",
]

def extract_skills(text: str) -> list[str]:
    text = text.lower()
    found = []
    for s in SKILLS:
        if re.search(rf"\b{re.escape(s)}\b", text):
            found.append(s)
    return found