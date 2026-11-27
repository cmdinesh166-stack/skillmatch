import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from backend.skills import extract_skills

df = pd.read_csv("data/jobs_clean.csv")
df = df[df["min_exp"] <= 2].copy()
df["skill_list"] = df["skills"].apply(extract_skills)
df = df[df["skill_list"].str.len() >= 3].reset_index(drop=True)

vec = TfidfVectorizer(analyzer=lambda x: x)
job_matrix = vec.fit_transform(df["skill_list"])


def recommend(student_skills, top_n=5):
    student = [s.lower().strip() for s in student_skills]
    cos = cosine_similarity(vec.transform([student]), job_matrix)[0]
    result = df.copy()
    result["matched"] = result["skill_list"].apply(
        lambda js: sum(s in student for s in js))
    result["coverage"] = result["matched"] / result["skill_list"].str.len()
    result["match"] = ((0.2 * cos + 0.8 * result["coverage"]) * 100).round(1)
    result["missing"] = result["skill_list"].apply(
        lambda js: [s for s in js if s not in student])
    result = result.sort_values(["match", "matched"], ascending=False)
    result = result.drop_duplicates("company").head(top_n)
    return result[["company", "role", "match", "missing"]]


if __name__ == "__main__":
    print("Data student:")
    print(recommend(["python", "sql", "machine learning", "excel"]).to_string())
    print("\nJava student:")
    print(recommend(["java", "sql", "data structures"]).to_string())