import os
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# LOAD JOB DATA
# --------------------------------------------------

def load_job_data():

    base_dir = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    file_path = os.path.join(
        base_dir,
        "data",
        "job_roles.csv"
    )

    return pd.read_csv(file_path)


# --------------------------------------------------
# NORMALIZE SKILLS
# --------------------------------------------------

def normalize_skill(skill):

    return (
        str(skill)
        .strip()
        .lower()
        .replace("scikit learn", "scikit-learn")
        .replace("powerbi", "power bi")
    )


# --------------------------------------------------
# JOB RECOMMENDER
# --------------------------------------------------

def recommend_jobs(resume_text, skills):

    job_data = load_job_data()

    recommendations = []

    # --------------------------------------------------
    # USER SKILLS
    # --------------------------------------------------

    user_skills = set(
        normalize_skill(skill)
        for skill in skills
    )

    # Add extracted skills to resume content
    skills_text = " ".join(skills)

    resume_content = (
        resume_text + " " + skills_text
    )


    # --------------------------------------------------
    # CREATE JOB PROFILES
    # --------------------------------------------------

    job_profiles = []

    for _, row in job_data.iterrows():

        job_role = str(
            row["Job Role"]
        )

        required_skills_text = str(
            row["Skills"]
        )

        job_profile = (
            job_role
            + " "
            + required_skills_text
        )

        job_profiles.append(
            job_profile
        )


    # --------------------------------------------------
    # TF-IDF NLP SIMILARITY
    # --------------------------------------------------

    all_documents = (
        [resume_content]
        + job_profiles
    )

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(
        all_documents
    )

    resume_vector = tfidf_matrix[0]

    job_vectors = tfidf_matrix[1:]

    similarity_scores = cosine_similarity(
        resume_vector,
        job_vectors
    )[0]


    # --------------------------------------------------
    # ANALYZE EACH JOB ROLE
    # --------------------------------------------------

    for index, row in job_data.iterrows():

        job_role = str(
            row["Job Role"]
        )

        required_skills = [
            skill.strip()
            for skill in str(
                row["Skills"]
            ).split(",")
        ]


        # ----------------------------------------------
        # NORMALIZED REQUIRED SKILLS
        # ----------------------------------------------

        required_skills_normalized = set(
            normalize_skill(skill)
            for skill in required_skills
        )


        # ----------------------------------------------
        # MATCHED SKILLS
        # ----------------------------------------------

        matched_skill_names = []

        for skill in required_skills:

            normalized = normalize_skill(
                skill
            )

            if normalized in user_skills:

                matched_skill_names.append(
                    skill
                )


        matched_skills_count = len(
            matched_skill_names
        )


        # ----------------------------------------------
        # MISSING SKILLS
        # ----------------------------------------------

        missing_skills = []

        for skill in required_skills:

            normalized = normalize_skill(
                skill
            )

            if normalized not in user_skills:

                missing_skills.append(
                    skill
                )


        # ----------------------------------------------
        # SKILL MATCH %
        # ----------------------------------------------

        if len(required_skills_normalized) > 0:

            skill_match = (
                matched_skills_count
                /
                len(required_skills_normalized)
            ) * 100

        else:

            skill_match = 0


        # ----------------------------------------------
        # AI/NLP SIMILARITY %
        # ----------------------------------------------

        ai_similarity = (
            similarity_scores[index]
            * 100
        )


        # ----------------------------------------------
        # FINAL MATCH SCORE
        # ----------------------------------------------

        final_match = (
            (ai_similarity * 0.60)
            +
            (skill_match * 0.40)
        )


        # ----------------------------------------------
        # EXPERIENCE / CONTENT BONUS
        # ----------------------------------------------

        resume_lower = resume_text.lower()

        role_keywords = (
            job_role.lower()
            .split()
        )

        keyword_matches = sum(
            1
            for keyword in role_keywords
            if keyword in resume_lower
        )


        if keyword_matches > 0:

            final_match += 5


        # Keep score between 0 and 100
        final_match = min(
            max(final_match, 0),
            100
        )


        # --------------------------------------------------
        # SAVE RECOMMENDATION
        # --------------------------------------------------

        recommendations.append({

            "Job Role": job_role,

            "Match": round(
                final_match,
                2
            ),

            "AI Similarity": round(
                ai_similarity,
                2
            ),

            "Skill Match": round(
                skill_match,
                2
            ),

            "Matched Skills":
                sorted(
                    matched_skill_names
                ),

            "Missing Skills":
                missing_skills

        })


    # --------------------------------------------------
    # SORT BY FINAL MATCH
    # --------------------------------------------------

    recommendations.sort(
        key=lambda item: item["Match"],
        reverse=True
    )


    return recommendations