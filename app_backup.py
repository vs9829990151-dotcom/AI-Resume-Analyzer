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


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>

    .title {
        font-size: 42px;
        font-weight: 700;
    }

    .subtitle {
        font-size: 18px;
        color: #666;
    }

    .skill {
        display: inline-block;
        padding: 6px 12px;
        margin: 4px;
        border-radius: 20px;
        background-color: #f0f2f6;
        font-size: 14px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("⚙️ AI Resume Analyzer")

st.sidebar.info(
    "Upload your resume to analyze skills, "
    "resume quality, job roles and skill gaps."
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="title">📄 AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Analyze your resume, discover skill gaps and find suitable job roles.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# FILE UPLOAD
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "📤 Upload your Resume",
    type=["pdf", "docx"]
)


if uploaded_file is not None:

    # --------------------------------------------------
    # TEXT EXTRACTION
    # --------------------------------------------------

    with st.spinner("🔍 Analyzing your resume..."):

        resume_text = extract_text(
            uploaded_file
        )


    if not resume_text.strip():

        st.error(
            "❌ Could not extract text from this resume."
        )

        st.stop()


    # --------------------------------------------------
    # SKILL EXTRACTION
    # --------------------------------------------------

    skills = extract_skills(
        resume_text
    )


    # --------------------------------------------------
    # RESUME SCORE
    # --------------------------------------------------

    score = calculate_resume_score(
        resume_text,
        skills
    )


    breakdown = calculate_score_breakdown(
        resume_text,
        skills
    )


    # --------------------------------------------------
    # IMPROVEMENT SUGGESTIONS
    # --------------------------------------------------

    suggestions = get_improvement_suggestions(
        resume_text,
        skills
    )


    # --------------------------------------------------
    # JOB RECOMMENDATIONS
    # --------------------------------------------------

    recommendations = recommend_jobs(
        resume_text,
        skills
    )


    # --------------------------------------------------
    # RESUME OVERVIEW
    # --------------------------------------------------

    st.subheader("📊 Resume Overview")

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            "Resume Score",
            f"{score}/100"
        )


    with col2:

        st.metric(
            "Skills Detected",
            len(skills)
        )


    with col3:

        st.metric(
            "Word Count",
            breakdown["Word Count"]
        )


    with col4:

        if recommendations:

            st.metric(
                "Best Match",
                recommendations[0]["Job Role"]
            )

        else:

            st.metric(
                "Best Match",
                "N/A"
            )


    # --------------------------------------------------
    # DETECTED SKILLS
    # --------------------------------------------------

    st.subheader("🧠 Detected Skills")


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


    # --------------------------------------------------
    # SCORE BREAKDOWN
    # --------------------------------------------------

    st.subheader("📈 Resume Score Breakdown")


    score_col1, score_col2 = st.columns(2)


    with score_col1:

        breakdown_df = pd.DataFrame({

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

        })


        st.bar_chart(
            breakdown_df.set_index(
                "Category"
            )
        )


    with score_col2:

        st.markdown(
            "### Score Details"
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


    st.divider()


    # --------------------------------------------------
    # SECTION ANALYSIS
    # --------------------------------------------------

    st.subheader("📋 Section Analysis")


    section_details = breakdown[
        "Section Details"
    ]


    section_col1, section_col2 = st.columns(2)


    with section_col1:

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
            "### Contact Information"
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


    # --------------------------------------------------
    # IMPROVEMENT SUGGESTIONS
    # --------------------------------------------------

    st.subheader(
        "💡 Resume Improvement Suggestions"
    )


    for suggestion in suggestions:

        st.warning(
            f"💡 {suggestion}"
        )


    st.divider()


    # --------------------------------------------------
    # JOB RECOMMENDATIONS
    # --------------------------------------------------

    st.subheader(
        "🎯 Job Recommendations"
    )


    if recommendations:

        top_recommendations = recommendations[:5]


        for index, job in enumerate(
            top_recommendations,
            start=1
        ):

            st.markdown(
                f"### {index}. {job['Job Role']}"
            )


            col1, col2, col3 = st.columns(3)


            with col1:

                st.metric(
                    "Overall Match",
                    f"{job['Match']}%"
                )


            with col2:

                st.metric(
                    "AI / NLP Similarity",
                    f"{job['AI Similarity']}%"
                )


            with col3:

                st.metric(
                    "Skill Match",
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


        # --------------------------------------------------
        # BEST CAREER MATCH
        # --------------------------------------------------

        best_job = recommendations[0]


        st.subheader(
            "🏆 Best Career Match"
        )


        st.success(
            f"Your strongest career match is "
            f"**{best_job['Job Role']}** "
            f"with an overall match of "
            f"**{best_job['Match']}%**."
        )


        # --------------------------------------------------
        # SKILL GAP
        # --------------------------------------------------

        st.subheader(
            "📚 Skill Gap"
        )


        missing_skills = best_job[
            "Missing Skills"
        ]


        if missing_skills:

            st.info(
                f"To become more suitable for "
                f"**{best_job['Job Role']}**, "
                f"you should consider learning:"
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


        # --------------------------------------------------
        # PERSONALIZED LEARNING ROADMAP
        # --------------------------------------------------

        st.subheader(
            "🚀 Personalized Learning Roadmap"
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
                    f"### {index}. {item['Skill']}"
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


        # --------------------------------------------------
        # CAREER MATCH ANALYTICS
        # --------------------------------------------------

        st.subheader(
            "📊 Career Match Analytics"
        )


        chart_data = pd.DataFrame({

            "Job Role": [
                job["Job Role"]
                for job in top_recommendations
            ],

            "Match": [
                job["Match"]
                for job in top_recommendations
            ]

        })


        st.bar_chart(
            chart_data.set_index(
                "Job Role"
            )
        )


    else:

        st.warning(
            "No job recommendations available."
        )


else:

    # --------------------------------------------------
    # EMPTY STATE
    # --------------------------------------------------

    st.info(
        "👆 Upload a PDF or DOCX resume "
        "to start the analysis."
    )


    st.markdown(
        """
        ### What this tool analyzes:

        🔹 Resume quality score  
        🔹 Technical skills  
        🔹 Resume sections  
        🔹 Job-role matching  
        🔹 AI/NLP similarity  
        🔹 Skill gaps  
        🔹 Personalized learning roadmap  
        🔹 Resume improvement suggestions
        """
    )