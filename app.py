import streamlit as st
import pandas as pd

from src.resume_parser import extract_text
from src.skill_extractor import extract_skills
from src.resume_scorer import (
    calculate_resume_score,
    calculate_score_breakdown,
    get_improvement_suggestions
)
from src.job_recommender import recommend_jobs
from src.learning_roadmap import get_learning_roadmap


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background-color: #f8fafc;
    }

    /* Header */
    .main-title {
        font-size: 42px;
        font-weight: 800;
        color: #111827;
        margin-bottom: 4px;
    }

    .main-subtitle {
        font-size: 17px;
        color: #64748b;
        margin-bottom: 20px;
    }

    /* Cards */
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
        min-height: 125px;
    }

    .metric-title {
        font-size: 14px;
        color: #64748b;
        font-weight: 600;
    }

    .metric-value {
        font-size: 28px;
        font-weight: 800;
        color: #111827;
        margin-top: 8px;
    }

    /* Skill badge */
    .skill {
        display: inline-block;
        padding: 7px 13px;
        margin: 4px;
        border-radius: 20px;
        background: #eef2ff;
        color: #3730a3;
        border: 1px solid #c7d2fe;
        font-size: 13px;
        font-weight: 600;
    }

    /* Job card */
    .job-card {
        background: white;
        padding: 22px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        margin-bottom: 16px;
        box-shadow: 0 3px 12px rgba(15, 23, 42, 0.05);
    }

    .job-title {
        font-size: 21px;
        font-weight: 750;
        color: #111827;
    }

    /* Section heading */
    .section-heading {
        font-size: 25px;
        font-weight: 750;
        color: #111827;
        margin-top: 15px;
        margin-bottom: 12px;
    }

    /* Info box */
    .info-card {
        background: white;
        padding: 22px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        margin-bottom: 18px;
    }

    /* Roadmap card */
    .roadmap-card {
        background: white;
        padding: 20px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
        margin-bottom: 15px;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e2e8f0;
    }

    /* Upload box */
    [data-testid="stFileUploader"] {
        background: white;
        padding: 15px;
        border-radius: 16px;
        border: 1px solid #e2e8f0;
    }

    /* Remove excessive top spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    """
    <h2 style="margin-bottom:5px;">📄 AI Resume Analyzer</h2>
    <p style="color:#64748b;">
    AI-powered resume analysis and career guidance.
    </p>
    """,
    unsafe_allow_html=True
)

st.sidebar.divider()

st.sidebar.markdown("### 🔍 What We Analyze")

st.sidebar.markdown(
    """
    ✅ Resume Quality Score  
    ✅ Technical Skills  
    ✅ Resume Sections  
    ✅ Job Role Matching  
    ✅ AI/NLP Similarity  
    ✅ Skill Gaps  
    ✅ Learning Roadmap  
    ✅ Improvement Suggestions
    """
)

st.sidebar.divider()

st.sidebar.caption(
    "AI Resume Analyzer • Career Intelligence Dashboard"
)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">📄 AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="main-subtitle">
    Analyze your resume, identify skill gaps and discover the career roles
    that best match your profile.
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# FILE UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "📤 Upload your Resume",
    type=["pdf", "docx"],
    help="Upload your resume in PDF or DOCX format."
)


# =========================================================
# ANALYSIS
# =========================================================

if uploaded_file is not None:

    with st.spinner("🔍 Analyzing your resume..."):

        resume_text = extract_text(
            uploaded_file
        )

    if not resume_text.strip():

        st.error(
            "❌ Could not extract text from this resume."
        )

        st.stop()


    # =====================================================
    # SKILL EXTRACTION
    # =====================================================

    skills = extract_skills(
        resume_text
    )


    # =====================================================
    # SCORE
    # =====================================================

    score = calculate_resume_score(
        resume_text,
        skills
    )

    breakdown = calculate_score_breakdown(
        resume_text,
        skills
    )


    # =====================================================
    # SUGGESTIONS
    # =====================================================

    suggestions = get_improvement_suggestions(
        resume_text,
        skills
    )


    # =====================================================
    # JOB RECOMMENDATIONS
    # =====================================================

    recommendations = recommend_jobs(
        resume_text,
        skills
    )


    # =====================================================
    # RESUME OVERVIEW
    # =====================================================

    st.markdown(
        '<div class="section-heading">📊 Resume Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">📄 Resume Score</div>
                <div class="metric-value">{score}/100</div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col2:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">🧠 Skills Detected</div>
                <div class="metric-value">{len(skills)}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col3:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">📝 Word Count</div>
                <div class="metric-value">{breakdown["Word Count"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col4:

        best_match = (
            recommendations[0]["Job Role"]
            if recommendations
            else "N/A"
        )

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">🎯 Best Career Match</div>
                <div class="metric-value" style="font-size:20px;">
                    {best_match}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


    st.markdown("")


    # =====================================================
    # DETECTED SKILLS
    # =====================================================

    st.markdown(
        '<div class="section-heading">🧠 Detected Skills</div>',
        unsafe_allow_html=True
    )

    if skills:

        skill_html = ""

        for skill in skills:

            skill_html += (
                f'<span class="skill">{skill}</span>'
            )

        st.markdown(
            skill_html,
            unsafe_allow_html=True
        )

    else:

        st.warning(
            "No supported technical skills detected."
        )


    st.divider()


    # =====================================================
    # SCORE BREAKDOWN
    # =====================================================

    st.markdown(
        '<div class="section-heading">📈 Resume Score Breakdown</div>',
        unsafe_allow_html=True
    )

    score_col1, score_col2 = st.columns(2)


    with score_col1:

        breakdown_df = pd.DataFrame(
            {
                "Category": [
                    "Skills",
                    "Sections",
                    "Content",
                    "Contact"
                ],

                "Score": [
                    breakdown["Skills Score"],
                    breakdown["Section Score"],
                    breakdown["Content Score"],
                    breakdown["Contact Score"]
                ]
            }
        )

        st.bar_chart(
            breakdown_df.set_index(
                "Category"
            )
        )


    with score_col2:

        st.markdown(
            """
            <div class="info-card">
            <h3>📋 Score Details</h3>
            """,
            unsafe_allow_html=True
        )

        st.write(
            f"🧠 **Skills Score:** "
            f"{breakdown['Skills Score']}/40"
        )

        st.write(
            f"📑 **Section Score:** "
            f"{breakdown['Section Score']}/30"
        )

        st.write(
            f"📝 **Content Score:** "
            f"{breakdown['Content Score']}/20"
        )

        st.write(
            f"📞 **Contact Score:** "
            f"{breakdown['Contact Score']}/10"
        )

        st.markdown(
            "</div>",
            unsafe_allow_html=True
        )


    st.divider()


    # =====================================================
    # SECTION ANALYSIS
    # =====================================================

    st.markdown(
        '<div class="section-heading">📋 Resume Section Analysis</div>',
        unsafe_allow_html=True
    )

    section_details = breakdown[
        "Section Details"
    ]

    section_col1, section_col2 = st.columns(2)


    with section_col1:

        st.markdown("### 📑 Resume Sections")

        for section, found in section_details.items():

            if found:

                st.success(
                    f"✅ {section}"
                )

            else:

                st.error(
                    f"❌ {section}"
                )


    with section_col2:

        contact_details = breakdown[
            "Contact Details"
        ]

        st.markdown(
            "### 📞 Contact Information"
        )

        for item, found in contact_details.items():

            if found:

                st.success(
                    f"✅ {item}"
                )

            else:

                st.error(
                    f"❌ {item}"
                )


    st.divider()


    # =====================================================
    # IMPROVEMENT SUGGESTIONS
    # =====================================================

    st.markdown(
        '<div class="section-heading">💡 Resume Improvement Suggestions</div>',
        unsafe_allow_html=True
    )

    for suggestion in suggestions:

        st.warning(
            f"💡 {suggestion}"
        )


    st.divider()


    # =====================================================
    # JOB RECOMMENDATIONS
    # =====================================================

    st.markdown(
        '<div class="section-heading">🎯 Recommended Career Roles</div>',
        unsafe_allow_html=True
    )

    if recommendations:

        top_recommendations = recommendations[:5]


        for index, job in enumerate(
            top_recommendations,
            start=1
        ):

            st.markdown(
                f"""
                <div class="job-card">
                    <div class="job-title">
                        {index}. {job['Job Role']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)


            with col1:

                st.metric(
                    "🎯 Overall Match",
                    f"{job['Match']}%"
                )


            with col2:

                st.metric(
                    "🤖 AI Similarity",
                    f"{job['AI Similarity']}%"
                )


            with col3:

                st.metric(
                    "🧠 Skill Match",
                    f"{job['Skill Match']}%"
                )


            if job["Matched Skills"]:

                st.write(
                    "✅ **Matched Skills:** "
                    + ", ".join(
                        job["Matched Skills"]
                    )
                )

            else:

                st.write(
                    "✅ **Matched Skills:** None"
                )


            if job["Missing Skills"]:

                st.write(
                    "❌ **Missing Skills:** "
                    + ", ".join(
                        job["Missing Skills"]
                    )
                )

            else:

                st.success(
                    "🎉 No major skill gaps detected!"
                )


            st.divider()


        # =================================================
        # BEST CAREER MATCH
        # =================================================

        best_job = recommendations[0]

        st.markdown(
            '<div class="section-heading">🏆 Best Career Match</div>',
            unsafe_allow_html=True
        )

        st.success(
            f"Your strongest career match is "
            f"**{best_job['Job Role']}** "
            f"with an overall match of "
            f"**{best_job['Match']}%**."
        )


        # =================================================
        # SKILL GAP
        # =================================================

        st.markdown(
            '<div class="section-heading">📚 Skill Gap Analysis</div>',
            unsafe_allow_html=True
        )

        missing_skills = best_job[
            "Missing Skills"
        ]

        if missing_skills:

            st.info(
                f"To become more suitable for "
                f"**{best_job['Job Role']}**, "
                f"consider learning the following skills:"
            )

            for index, skill in enumerate(
                missing_skills,
                start=1
            ):

                st.markdown(
                    f"**{index}. {skill}**"
                )

        else:

            st.success(
                "🎉 Your resume already contains "
                "the major skills required for "
                "your best career match."
            )


        # =================================================
        # LEARNING ROADMAP
        # =================================================

        st.markdown(
            '<div class="section-heading">🚀 Personalized Learning Roadmap</div>',
            unsafe_allow_html=True
        )

        roadmap = get_learning_roadmap(
            missing_skills
        )

        if roadmap:

            st.info(
                "This roadmap is generated according "
                "to the skill gaps of your best career match."
            )

            for index, item in enumerate(
                roadmap,
                start=1
            ):

                st.markdown(
                    f"""
                    <div class="roadmap-card">
                        <h3>{index}. {item['Skill']}</h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                col1, col2 = st.columns(2)


                with col1:

                    st.write(
                        "🎯 **Why Learn This?**"
                    )

                    st.write(
                        item["Why"]
                    )

                    st.write(
                        "🔥 **Priority:** "
                        f"{item['Priority']}"
                    )


                with col2:

                    st.write(
                        "⏱️ **Estimated Time:** "
                        f"{item['Estimated Time']}"
                    )

                    st.write(
                        "📚 **Topics to Learn:**"
                    )

                    for topic in item["Topics"]:

                        st.write(
                            f"• {topic}"
                        )


                st.divider()


        else:

            st.success(
                "🎉 No additional learning roadmap "
                "is required for your current skill gaps."
            )


        # =================================================
        # CAREER MATCH ANALYTICS
        # =================================================

        st.markdown(
            '<div class="section-heading">📊 Career Match Analytics</div>',
            unsafe_allow_html=True
        )

        chart_data = pd.DataFrame(
            {
                "Job Role": [
                    job["Job Role"]
                    for job in top_recommendations
                ],

                "Match": [
                    job["Match"]
                    for job in top_recommendations
                ]
            }
        )

        st.bar_chart(
            chart_data.set_index(
                "Job Role"
            )
        )


    else:

        st.warning(
            "No job recommendations available."
        )


# =========================================================
# EMPTY STATE
# =========================================================

else:

    st.markdown(
        """
        <div class="info-card">
            <h2>👋 Welcome to AI Resume Analyzer</h2>
            <p style="color:#64748b;">
            Upload your resume to get an AI-powered analysis
            of your skills, resume quality and career opportunities.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        "### 🚀 What this tool provides"
    )

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.info(
            "📊 **Resume Score**\n\n"
            "Evaluate your resume quality."
        )


    with col2:

        st.info(
            "🧠 **Skill Analysis**\n\n"
            "Detect important technical skills."
        )


    with col3:

        st.info(
            "🎯 **Career Matching**\n\n"
            "Find suitable job roles."
        )


    with col4:

        st.info(
            "🚀 **Learning Roadmap**\n\n"
            "Identify what to learn next."
        )