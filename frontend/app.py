import requests
import streamlit as st

API = "http://127.0.0.1:8000"

st.set_page_config(page_title="SkillMatch", page_icon="🎯")
st.title("🎯 SkillMatch")
st.caption("Find companies that match your skills")

skills = requests.get(f"{API}/skills").json()
selected = st.multiselect("Select your skills", skills)
top_n = st.slider("Number of companies", 3, 10, 5)

if st.button("Find companies"):
    if not selected:
        st.warning("Select at least one skill")
    else:
        res = requests.post(
            f"{API}/recommend",
            json={"skills": selected, "top_n": top_n},
        )
        for r in res.json():
            st.subheader(f"{r['company']} - {r['match']}%")
            st.write(f"Role: {r['role']}")
            if r["missing"]:
                st.write("Missing skills: " + ", ".join(r["missing"]))
            else:
                st.success("You have all the required skills")