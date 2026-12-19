import streamlit as st
import plotly.graph_objects as go

from analyzer import extract_resume_text, analyze_resume


# PAGE CONFIGURATION
st.set_page_config(
    page_title="ResumeMatch AI",
    page_icon="🎯",
    layout="wide"
)


# CUSTOM DESIGN
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
}

.hero {
    background: linear-gradient(135deg, #172554, #312e81);
    padding: 40px;
    border-radius: 20px;
    margin-bottom: 30px;
    border: 1px solid #3730a3;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    color: white;
}

.hero p {
    color: #c7d2fe;
    font-size: 16px;
}

.card {
    background: #151f32;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #263449;
    margin-bottom: 20px;
}

.metric {
    font-size: 34px;
    font-weight: 800;
    color: #818cf8;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #f8fafc;
    margin: 25px 0 15px;
}

.skill {
    display: inline-block;
    background: #1e3a5f;
    color: #93c5fd;
    padding: 7px 13px;
    border-radius: 20px;
    margin: 4px;
}

.missing {
    display: inline-block;
    background: #4c1d2b;
    color: #fda4af;
    padding: 7px 13px;
    border-radius: 20px;
    margin: 4px;
}

.tip {
    background: #172554;
    padding: 15px;
    border-left: 4px solid #818cf8;
    border-radius: 8px;
    margin-bottom: 10px;
}

div.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px;
    font-weight: 700;
    width: 100%;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero">
    <h1>🎯 ResumeMatch AI</h1>
    <p>
    Discover how well your resume matches a job description.
    Identify skill gaps, analyse keywords and improve your
    chances of getting shortlisted.
    </p>
</div>
""", unsafe_allow_html=True)


# INPUT SECTION
col1, col2 = st.columns(2)

with col1:

    st.markdown(
        '<div class="section-title">📄 Upload Your Resume</div>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file:
        st.success(f"Uploaded: {uploaded_file.name}")


with col2:

    st.markdown(
        '<div class="section-title">💼 Job Description</div>',
        unsafe_allow_html=True
    )

    job_description = st.text_area(
        "Paste the job description",
        height=200,
        placeholder="Paste the complete job description here..."
    )


# ANALYSE BUTTON
st.markdown("<br>", unsafe_allow_html=True)

analyze_button = st.button(
    "🚀 Analyse Resume Match",
    use_container_width=True
)


# ANALYSIS PROCESS
if analyze_button:

    if not uploaded_file:

        st.error("Please upload your resume.")

    elif not job_description.strip():

        st.error("Please paste a job description.")

    else:

        try:

            with st.spinner("Analysing your resume..."):

                resume_text = extract_resume_text(uploaded_file)

                if len(resume_text.strip()) < 50:
                    st.error(
                        "Unable to extract enough text. "
                        "Please upload a text-based resume."
                    )
                    st.stop()

                results = analyze_resume(
                    resume_text,
                    job_description
                )

            # RESULTS
            st.markdown("---")

            st.markdown(
                '<div class="section-title">📊 Analysis Results</div>',
                unsafe_allow_html=True
            )

            score = results["match_score"]

            col1, col2, col3 = st.columns(3)

            with col1:

                st.markdown(f"""
                <div class="card">
                    <h3>Overall Match</h3>
                    <div class="metric">{score}%</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:

                st.markdown(f"""
                <div class="card">
                    <h3>Matched Keywords</h3>
                    <div class="metric">
                    {len(results['matched_keywords'])}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with col3:

                st.markdown(f"""
                <div class="card">
                    <h3>Missing Keywords</h3>
                    <div class="metric">
                    {len(results['missing_keywords'])}
                    </div>
                </div>
                """, unsafe_allow_html=True)


            # GAUGE CHART
            st.markdown(
                '<div class="section-title">Match Score</div>',
                unsafe_allow_html=True
            )

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=score,
                    number={
                        "suffix": "%",
                        "font": {
                            "size": 45,
                            "color": "#818cf8"
                        }
                    },
                    gauge={
                        "axis": {"range": [0, 100]},
                        "bar": {"color": "#818cf8"},
                        "bgcolor": "#151f32",
                        "borderwidth": 0,
                        "steps": [
                            {"range": [0, 40], "color": "#4c1d2b"},
                            {"range": [40, 70], "color": "#713f12"},
                            {"range": [70, 100], "color": "#14532d"}
                        ]
                    }
                )
            )

            fig.update_layout(
                height=300,
                paper_bgcolor="#0b1120",
                font={"color": "white"}
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


            # MATCHED KEYWORDS
            st.markdown(
                '<div class="section-title">✅ Matched Keywords</div>',
                unsafe_allow_html=True
            )

            matched = results["matched_keywords"]

            if matched:

                html = "".join(
                    f'<span class="skill">{word}</span>'
                    for word in matched
                )

                st.markdown(html, unsafe_allow_html=True)

            else:

                st.info("No matching keywords found.")


            # MISSING KEYWORDS
            st.markdown(
                '<div class="section-title">⚠️ Missing Keywords</div>',
                unsafe_allow_html=True
            )

            missing = results["missing_keywords"]

            if missing:

                html = "".join(
                    f'<span class="missing">{word}</span>'
                    for word in missing
                )

                st.markdown(html, unsafe_allow_html=True)

            else:

                st.success("All identified keywords were found.")


            # RECOMMENDATIONS
            st.markdown(
                '<div class="section-title">💡 Recommendations</div>',
                unsafe_allow_html=True
            )

            for tip in results["recommendations"]:

                st.markdown(
                    f'<div class="tip">💡 {tip}</div>',
                    unsafe_allow_html=True
                )


            # DOWNLOAD REPORT
            report = f"""
RESUMEMATCH AI - ANALYSIS REPORT

Overall Match Score: {score}%

MATCHED KEYWORDS:
{', '.join(matched)}

MISSING KEYWORDS:
{', '.join(missing)}

RECOMMENDATIONS:
{chr(10).join(results['recommendations'])}

This is an automated text-matching estimate,
not a prediction of recruitment success.
"""

            st.download_button(
                "⬇️ Download Analysis Report",
                data=report,
                file_name="resume_match_report.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Analysis error: {str(e)}")


# FOOTER
st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#64748b; padding:15px;">
    ResumeMatch AI | Built with Python and Streamlit
    <br>
    Open Source Project | MIT License
</div>
""", unsafe_allow_html=True)
