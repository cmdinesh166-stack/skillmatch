SKILLS = [
    "python", "java", "sql", "machine learning", "deep learning",
    "nlp", "pandas", "numpy", "excel", "power bi", "tableau",
    "html", "css", "javascript", "react", "fastapi", "git",
    "data structures", "algorithms", "aws", "docker",
]

def extract_skills(text: str) -> list[str]:
    text = text.lower()
    return [s for s in SKILLS if s in text]