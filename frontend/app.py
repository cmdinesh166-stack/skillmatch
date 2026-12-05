import requests
import streamlit as st

try:
    API = st.secrets["API_URL"]
except Exception:
    API = "http://127.0.0.1:8000"

ROADMAP = {
    "python": "Learn basics, then pandas and numpy. Build 2 small projects. (2-3 weeks)",
    "java": "Core Java, OOP, collections. Solve 50 DSA problems. (3-4 weeks)",
    "sql": "SELECT, JOIN, GROUP BY, subqueries. Practice 40 queries. (1-2 weeks)",
    "mysql": "Install MySQL, practice queries and joins on a sample database. (1 week)",
    "machine learning": "Learn scikit-learn: regression, classification, evaluation. Do 2 projects. (4 weeks)",
    "deep learning": "Neural network basics, then TensorFlow or PyTorch mini project. (4 weeks)",
    "nlp": "Text cleaning, TF-IDF, then a small text classifier. (2-3 weeks)",
    "excel": "Formulas, pivot tables, charts, VLOOKUP. (1 week)",
    "power bi": "Import data, build a 1-page dashboard, publish it. (1-2 weeks)",
    "tableau": "Connect a dataset and build 3 dashboards. (1-2 weeks)",
    "data analysis": "pandas for cleaning and analysis on a Kaggle dataset. (2 weeks)",
    "data visualization": "matplotlib or seaborn, plus one dashboard project. (1-2 weeks)",
    "data structures": "Arrays, strings, linked lists, stacks, trees. Solve problems daily. (4 weeks)",
    "big data": "Hadoop and Spark concepts, then a small PySpark exercise. (3 weeks)",
    "spark": "PySpark basics: DataFrames and transformations. (2 weeks)",
    "aws": "Cloud basics: EC2, S3, IAM. Try the free tier. (2 weeks)",
    "azure": "Cloud basics: VMs, storage, a small deployment. (2 weeks)",
    "linux": "Terminal commands, file permissions, shell basics. (1 week)",
    "javascript": "Core JS, DOM, then a small web project. (3 weeks)",
}


def show_results(results):
    for r in results:
        st.subheader(f"{r['company']} - {r['match']}%")
        st.write(f"Role: {r['role']}")
        if r["missing"]:
            st.write("Missing skills: " + ", ".join(r["missing"]))
            with st.expander("Learning roadmap"):
                for s in r["missing"]:
                    tip = ROADMAP.get(s, "Search for a beginner course and build one mini project.")
                    st.write(f"**{s}**: {tip}")
        else:
            st.success("You have all the required skills")


st.set_page_config(page_title="SkillMatch", page_icon="🎯")
st.title("🎯 SkillMatch")
st.caption("Find companies that match your skills")

top_n = st.slider("Number of companies", 3, 10, 5)
tab_skills, tab_resume = st.tabs(["Select skills", "Upload resume"])

with tab_skills:
    skills = requests.get(f"{API}/skills").json()
    selected = st.multiselect("Select your skills", skills)
    if st.button("Find companies"):
        if not selected:
            st.warning("Select at least one skill")
        else:
            res = requests.post(f"{API}/recommend", json={"skills": selected, "top_n": top_n})
            show_results(res.json())

with tab_resume:
    max_kb = 100
    st.markdown(
        """
        <style>
        [data-testid="stFileUploaderDropzoneInstructions"] small { font-size: 0; }
        [data-testid="stFileUploaderDropzoneInstructions"] small::after {
            content: "100KB per file • PDF, DOCX, TXT";
            font-size: 0.875rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    uploaded = st.file_uploader(f"Upload your resume (PDF, DOCX or TXT, max {max_kb} KB)", type=["pdf", "docx", "txt"])
    if uploaded and uploaded.size > max_kb * 1024:
        st.error(f"File is too large ({uploaded.size // 1024} KB). Please upload a resume under {max_kb} KB.")
    elif uploaded and st.button("Scan resume"):
        res = requests.post(
            f"{API}/scan-resume",
            files={"file": (uploaded.name, uploaded.getvalue())},
            params={"top_n": top_n},
        )
        data = res.json()
        if not data["skills"]:
            st.warning("No known skills found in this resume. Try a text-based PDF or a DOCX.")
        else:
            st.success("Skills found in your resume: " + ", ".join(data["skills"]))
            show_results(data["recommendations"])
