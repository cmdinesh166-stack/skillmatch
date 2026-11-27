import pandas as pd
from collections import Counter

df = pd.read_csv("data/jobs_clean.csv")
fresher = df[df["min_exp"] <= 2]

counter = Counter()
for row in fresher["skills"]:
    for s in row.split(","):
        s = s.strip()
        if s:
            counter[s] += 1

for skill, count in counter.most_common(50):
    print(skill, "-", count)