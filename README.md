# SkillMatch

An NLP-based placement company recommender. A student selects the skills they know, or uploads a resume, and SkillMatch suggests suitable companies with a match percentage, the missing skills, and a learning roadmap.
Live demo: https://skillmatch-8ujye56k5cd8fapppgnuxwk.streamlit.app


## Problem

Placement aspirants often do not know which companies and roles suit their skills, so they apply randomly and miss their skill gaps. SkillMatch compares a student's skills with real job requirements and recommends the best fits.

## Features

- Skill-based company recommendations with a match percentage
- Skill gap analysis: the missing skills for each job
- Learning roadmap for every missing skill
- Fresher-friendly jobs only (up to 2 years of experience)
- Resume scan: upload a PDF, DOCX or TXT resume, skills are detected automatically, and matching companies are shown

## Screenshots

![Results](screenshots/ui.png)

![Learning roadmap](screenshots/roadmap.png)

## How it works

1. Job data (about 12,000 Naukri data science postings) is cleaned and filtered to fresher roles, which leaves 3,698 jobs.
2. Skills are extracted from each job using a master list of 34 technical skills.
3. Each job is converted into a TF-IDF vector.
4. The student's skills are compared with every job using cosine similarity.
5. A skill coverage score (skills the student has divided by skills the job requires) is calculated, so extra skills do not lower the score.
6. The final match is 20% cosine similarity plus 80% skill coverage. One job per company is shown, ranked by match.
7. FastAPI serves the results and a Streamlit interface displays them.

For resume scan, the text is read from the uploaded file (pypdf for PDF, python-docx for DOCX), skills are detected with the same skills list, and the detected skills go through the same matching steps.

## Tech stack

Python, Pandas, NumPy, Scikit-learn, TF-IDF, Cosine Similarity, FastAPI, Streamlit, pypdf, python-docx, Git, GitHub

## API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/skills` | List of supported skills |
| POST | `/recommend` | Companies for a list of skills |
| POST | `/scan-resume` | Detect skills from a resume file and return companies |

Interactive API docs: `https://skillmatch-4-nk55.onrender.com/docs`

## Project structure

```
skillmatch/
├── backend/
│   ├── main.py          FastAPI app and endpoints
│   ├── matcher.py       TF-IDF, cosine similarity, coverage score
│   ├── skills.py        Skills list and skill extraction
│   ├── resume.py        Resume text reader (PDF, DOCX, TXT)
│   ├── clean.py         Dataset cleaning
│   ├── explore.py       Dataset exploration
│   └── top_skills.py    Most frequent skills in the data
├── frontend/
│   └── app.py           Streamlit interface
├── data/
│   └── jobs_clean.csv   Cleaned dataset
├── screenshots/
├── requirements.txt
└── README.md
```

## Run locally

1. Install the libraries:

   ```
   pip install -r requirements.txt
   ```

2. Start the backend:

   ```
   uvicorn backend.main:app --reload
   ```

3. In a new terminal, start the interface:

   ```
   streamlit run frontend/app.py
   ```

The cleaned file `data/jobs_clean.csv` is included. To rebuild it, place the Kaggle dataset at `data/jobs_raw.csv` and run `python backend/clean.py`.

## Deployment

- **Backend:** Render (free web service). Build command `pip install -r requirements.txt`, start command `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`.
- **Interface:** Streamlit Community Cloud, main file `frontend/app.py`. The backend address is set with the secret `API_URL`.
- The free Render service sleeps when idle, so the first request after a break can take about a minute.

## Data

Job data comes from the Kaggle dataset "Data Science Jobs in India - Naukri.com" by Anandhu H. The contents are released under the Database Contents License (DbCL) v1.0 and the database under the Open Database License (ODbL) v1.0. The file `data/jobs_clean.csv` in this repository is a cleaned, filtered version of that dataset and is shared under the ODbL.

## Limitations

- The dataset covers data science jobs only, so recommendations are strongest for Python, SQL, machine learning and analytics skills.
- Matching is keyword based and does not understand synonyms.
- Resume scan detects only the 34 skills in the skills list and cannot read scanned image PDFs.
- There is no CGPA filter because the dataset has no CGPA information.

## Future scope

- Add Java and web development job datasets
- Semantic skill matching with Sentence Transformers
- Larger skills list and OCR for scanned resumes

## Author

Dinesh Kumar Cgit add README.md