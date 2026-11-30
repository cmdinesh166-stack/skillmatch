# SkillMatch

An NLP-based placement company recommender. A student selects the skills they know, and SkillMatch suggests suitable companies, a match percentage, the missing skills, and a learning roadmap.

## Problem
Placement aspirants often do not know which companies and roles suit their skills, so they apply randomly and miss skill gaps. SkillMatch compares a student's skills with real job requirements and recommends the best fits.

## Features
- Skill-based company recommendations with match percentage
- Skill gap analysis (missing skills for each job)
- Learning roadmap for every missing skill
- Fresher-friendly jobs only (up to 2 years of experience)
- Resume scan: upload a PDF, DOCX or TXT resume, skills are detected automatically, and matching companies are shown

## How it works
1. Job data (about 12,000 Naukri data science postings) is cleaned and filtered for fresher roles
2. Skills are extracted from each job description using a master skills list
3. Jobs are converted to TF-IDF vectors
4. The student's skills are compared with each job using cosine similarity
5. The final score combines cosine similarity and skill coverage
6. FastAPI serves the results and a Streamlit UI displays them

## Tech stack
Python, Pandas, NumPy, Scikit-learn, TF-IDF, Cosine Similarity, FastAPI, Streamlit, Git, GitHub

## Screenshots
![Results](screenshots/ui.png)
![Roadmap](screenshots/roadmap.png)

## Run locally

1. Place the Kaggle dataset `naukri_data_science_jobs_india.csv` at `data/jobs_raw.csv`
2. Install the libraries:

```
pip install pandas numpy scikit-learn fastapi uvicorn streamlit requests
```

3. Clean the data:

```
python backend/clean.py
```

4. Start the backend:

```
uvicorn backend.main:app --reload
```

5. In a new terminal, start the UI:

```
streamlit run frontend/app.py
```
pip install pandas numpy scikit-learn fastapi uvicorn streamlit requests pypdf python-docx python-multipart

## Data
Job data comes from the Kaggle dataset "<Data Science Jobs in India - Naukri.com>" by <Anandhu H>, released under the Open Data Commons Database Contents License (DbCL) v1.0. The file data/jobs_clean.csv in this repository is a cleaned, filtered version of that dataset.
License – Database: Open Database, Contents: Database Contents

## Author
Dinesh Kumar C