import pandas as pd

df = pd.read_csv("data/jobs_raw.csv")
print("Rows, Columns:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 3 rows:\n", df.head(3).to_string())
print("\nMissing values:\n", df.isnull().sum())