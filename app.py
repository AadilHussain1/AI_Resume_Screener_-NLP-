import streamlit as st
import pandas as pd

from utils.file_reader import extract_text
from nlp.preprocess import clean_text
from nlp.similarity import similarity_score
from nlp.skills import extract_skills
from utils.scoring import ats_score
from utils.explain import explain_result

st.set_page_config(page_title="AI Resume Screener", layout="wide")

st.title("🤖 AI Powered Resume Screening System")

# Uploaders
jd_file = st.file_uploader(
    "📄 Upload Job Description",
    type=["pdf", "docx", "txt"]
)

resume_files = st.file_uploader(
    "📑 Upload Resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)

# Always show button
analyze = st.button("🔍 Analyze Resumes")

if analyze:
    if not jd_file:
        st.error("❌ Please upload a Job Description")
    elif not resume_files:
        st.error("❌ Please upload at least one resume")
    else:
        with st.spinner("Analyzing resumes using AI..."):

            # Read JD
            jd_text = extract_text(jd_file)
            jd_clean = clean_text(jd_text)

            skills = open("assets/skills_list.txt").read().splitlines()
            jd_skills = extract_skills(jd_text, skills)

            results = []

            for resume in resume_files:
                resume_text = extract_text(resume)
                resume_clean = clean_text(resume_text)

                similarity = similarity_score(resume_clean, jd_clean)

                resume_skills = extract_skills(resume_text, skills)

                skill_match = len(set(resume_skills) & set(jd_skills))
                skill_pct = (skill_match / max(len(jd_skills), 1)) * 100

                final_score = ats_score(similarity, skill_pct)
                missing = list(set(jd_skills) - set(resume_skills))

                results.append({
                    "Resume": resume.name,
                    "Similarity %": similarity,
                    "Skill Match %": round(skill_pct, 2),
                    "ATS Score": final_score,
                    "Explanation": explain_result(missing)
                })

            df = pd.DataFrame(results).sort_values(
                "ATS Score", ascending=False
            )

        st.success("✅ Analysis Complete")
        st.subheader("📊 Screening Results")
        st.dataframe(df)

        st.download_button(
            "⬇ Download Results",
            df.to_csv(index=False),
            "resume_screening_results.csv"
        )
