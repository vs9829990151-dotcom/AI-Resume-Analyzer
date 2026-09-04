import re


# --------------------------------------------------
# STANDARD SKILL NAMES
# --------------------------------------------------

SKILLS = [
    "Python",
    "C++",
    "C",
    "Java",
    "JavaScript",
    "HTML",
    "CSS",
    "SQL",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Machine Learning",
    "Deep Learning",
    "NLP",
    "Data Science",
    "Data Analytics",
    "Power BI",
    "Tableau",
    "SAS",
    "SAS Viya",
    "Excel",
    "TensorFlow",
    "PyTorch",
    "Keras",
    "Matplotlib",
    "Seaborn",
    "Git",
    "GitHub",
    "Flask",
    "Streamlit",
    "Django",
    "Statistics",
    "Feature Engineering",
    "Predictive Modeling"
]


# --------------------------------------------------
# SKILL ALIASES
# --------------------------------------------------

SKILL_ALIASES = {

    "ml": "Machine Learning",
    "machine learning": "Machine Learning",

    "dl": "Deep Learning",
    "deep learning": "Deep Learning",

    "nlp": "NLP",
    "natural language processing": "NLP",

    "powerbi": "Power BI",
    "power bi": "Power BI",

    "scikit learn": "Scikit-learn",
    "scikit-learn": "Scikit-learn",
    "sklearn": "Scikit-learn",

    "numpy": "NumPy",
    "pandas": "Pandas",

    "tensorflow": "TensorFlow",
    "pytorch": "PyTorch",

    "javascript": "JavaScript",
    "java script": "JavaScript",

    "html5": "HTML",
    "css3": "CSS",

    "data science": "Data Science",
    "data analytics": "Data Analytics",

    "power bi": "Power BI",
    "tableau": "Tableau",

    "github": "GitHub",
    "git": "Git",

    "streamlit": "Streamlit",
    "flask": "Flask",
    "django": "Django",

    "sas": "SAS",
    "sas viya": "SAS Viya",

    "excel": "Excel",

    "statistics": "Statistics",

    "feature engineering": "Feature Engineering",

    "predictive modeling": "Predictive Modeling"
}


# --------------------------------------------------
# EXTRACT SKILLS
# --------------------------------------------------

def extract_skills(text):

    found_skills = set()

    text_lower = text.lower()

    # ----------------------------------------------
    # Check standard skills
    # ----------------------------------------------

    for skill in SKILLS:

        skill_lower = skill.lower()

        if skill_lower == "c":

            pattern = r"(?<![a-z0-9+#])c(?![a-z0-9+#])"

        elif skill_lower == "c++":

            pattern = r"(?<![a-z0-9])c\+\+(?![a-z0-9])"

        else:

            escaped_skill = re.escape(
                skill_lower
            )

            pattern = (
                r"(?<![a-z0-9])"
                + escaped_skill
                + r"(?![a-z0-9])"
            )

        if re.search(pattern, text_lower):

            found_skills.add(skill)


    # ----------------------------------------------
    # Check aliases
    # ----------------------------------------------

    for alias, standard_skill in SKILL_ALIASES.items():

        escaped_alias = re.escape(alias)

        pattern = (
            r"(?<![a-z0-9])"
            + escaped_alias
            + r"(?![a-z0-9])"
        )

        if re.search(pattern, text_lower):

            found_skills.add(
                standard_skill
            )


    # ----------------------------------------------
    # Remove duplicate concepts
    # ----------------------------------------------

    if "NLP" in found_skills:

        found_skills.discard(
            "Natural Language Processing"
        )


    # ----------------------------------------------
    # Sort skills alphabetically
    # ----------------------------------------------

    return sorted(
        found_skills
    )