import pandas as pd

df = pd.read_csv("data/jobs_raw.csv")
df.columns = ["role", "company", "location", "experience", "skills"]

df = df.dropna().drop_duplicates()
for col in df.columns:
    df[col] = df[col].astype(str).str.strip()

df["skills"] = df["skills"].str.lower()
df["min_exp"] = df["experience"].str.extract(r"(\d+)").astype(float)

print("After removing duplicates:", df.shape)
print("Fresher-friendly jobs (min exp <= 2):", (df["min_exp"] <= 2).sum())

df.to_csv("data/jobs_clean.csv", index=False)
print("Saved data/jobs_clean.csv")