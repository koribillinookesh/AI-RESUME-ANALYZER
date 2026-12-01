import os, json
import streamlit as st
import plotly.express as px
from dotenv import load_dotenv
from src.analyzer import analyze_resume, extract_text

load_dotenv()
st.set_page_config(page_title="AI Resume Analyzer & Job Match", page_icon="🧩", layout="wide")
st.title("🧩 AI-Powered Resume Analyzer & Job Match Engine")
st.caption("Upload a resume, paste a job description, and get a transparent match score, skill gaps, and practical feedback.")

with st.sidebar:
    st.header("About this app")
    st.markdown("**Analysis modes**\n\n- AI-powered: set `OPENAI_API_KEY`\n- Local fallback: keyword-based analysis, no API key required")
    st.markdown("**Privacy note:** Resume content is processed locally in fallback mode. AI mode sends extracted resume text and job description to your configured model provider.")

col1, col2 = st.columns([1, 1])
with col1:
    resume_file = st.file_uploader("Upload your resume", type=["pdf", "docx", "txt"])
with col2:
    job_title = st.text_input("Target job title (optional)", placeholder="e.g., Data Analyst")
job_desc = st.text_area("Paste the target job description", height=260, placeholder="Paste the job description here...")

if st.button("Analyze resume & match", type="primary", use_container_width=True):
    if not resume_file:
        st.warning("Please upload a resume first.")
    elif not job_desc.strip():
        st.warning("Please paste a job description first.")
    else:
        try:
            resume_text = extract_text(resume_file)
            if not resume_text.strip():
                st.error("No readable text found. Try a text-based PDF or DOCX.")
            else:
                with st.spinner("Analyzing your resume and job requirements..."):
                    report = analyze_resume(resume_text, job_desc, job_title)
                st.session_state["report"] = report
        except Exception as e:
            st.error(f"Analysis failed: {e}")

report = st.session_state.get("report")
if report:
    st.divider()
    st.subheader("Your match report")
    score = int(report.get("match_score", 0))
    a, b, c = st.columns(3)
    a.metric("Overall match", f"{score}%", help="Weighted comparison of matched skills and keyword overlap.")
    b.metric("Matched skills", len(report.get("matched_skills", [])))
    c.metric("Missing / gap skills", len(report.get("missing_skills", [])))
    st.progress(max(0, min(100, score)) / 100)
    left, right = st.columns(2)
    with left:
        st.markdown("#### Skills you match")
        matches = report.get("matched_skills", [])
        if matches: st.success(" · ".join(matches))
        else: st.info("No exact skill matches found. Add relevant skills if you have them.")
        st.markdown("#### Suggested skills to improve")
        gaps = report.get("missing_skills", [])
        if gaps: st.warning(" · ".join(gaps))
        else: st.success("No gaps identified in the detected skill list.")
    with right:
        chart_data = {"Category": ["Matched", "Missing"], "Skills": [len(matches), len(gaps)]}
        if sum(chart_data["Skills"]):
            fig = px.pie(chart_data, values="Skills", names="Category", hole=.55, title="Skill coverage")
            st.plotly_chart(fig, use_container_width=True)
        st.markdown("#### Resume strengths")
        for item in report.get("strengths", []): st.write(f"- {item}")
    st.markdown("#### Recommendations")
    for item in report.get("recommendations", []): st.write(f"- {item}")
    st.markdown("#### Summary")
    st.write(report.get("summary", ""))
    with st.expander("Show structured report (JSON)"):
        st.json(report)
    st.download_button("Download report as JSON", data=json.dumps(report, indent=2), file_name="resume_match_report.json", mime="application/json")
