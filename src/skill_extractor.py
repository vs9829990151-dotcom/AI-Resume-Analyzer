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

    "python": "Python",

    "c++": "C++",
    "cpp": "C++",

    "c": "C",

    "java": "Java",

    "javascript": "JavaScript",
    "java script": "JavaScript",
    "js": "JavaScript",

    "html": "HTML",
    "html5": "HTML",

    "css": "CSS",
    "css3": "CSS",

    "sql": "SQL",
    "mysql": "SQL",
    "postgresql": "SQL",
    "postgres": "SQL",

    "pandas": "Pandas",

    "numpy": "NumPy",

    "scikit-learn": "Scikit-learn",
    "scikit learn": "Scikit-learn",
    "sklearn": "Scikit-learn",

    "machine learning": "Machine Learning",
    "machine-learning": "Machine Learning",
    "ml": "Machine Learning",

    "deep learning": "Deep Learning",
    "deep-learning": "Deep Learning",
    "dl": "Deep Learning",

    "nlp": "NLP",
    "natural language processing": "NLP",

    "data science": "Data Science",

    "data analytics": "Data Analytics",

    "power bi": "Power BI",
    "powerbi": "Power BI",

    "tableau": "Tableau",

    "sas": "SAS",

    "sas viya": "SAS Viya",

    "excel": "Excel",

    "tensorflow": "TensorFlow",

    "pytorch": "PyTorch",

    "keras": "Keras",

    "matplotlib": "Matplotlib",

    "seaborn": "Seaborn",

    "git": "Git",

    "github": "GitHub",

    "flask": "Flask",

    "streamlit": "Streamlit",

    "django": "Django",

    "statistics": "Statistics",

    "feature engineering": "Feature Engineering",

    "predictive modeling": "Predictive Modeling"
}


# --------------------------------------------------
# EXTRACT SKILLS
# --------------------------------------------------

def extract_skills(text):

    found_skills = set()

    if not text:
        return []

    text_lower = text.lower()


    # --------------------------------------------------
    # CHECK STANDARD SKILLS
    # --------------------------------------------------

    for skill in SKILLS:

        skill_lower = skill.lower()


        # Special handling for C
        if skill_lower == "c":

            pattern = r"(?<![a-z0-9+#])c(?![a-z0-9+#])"


        # Special handling for C++
        elif skill_lower == "c++":

            pattern = r"(?<![a-z0-9])c\+\+(?![a-z0-9])"


        else:

            escaped_skill = re.escape(skill_lower)

            pattern = (
                r"(?<![a-z0-9])"
                + escaped_skill
                + r"(?![a-z0-9])"
            )


        if re.search(pattern, text_lower):

            found_skills.add(skill)


    # --------------------------------------------------
    # CHECK ALIASES
    # --------------------------------------------------

    for alias, standard_skill in SKILL_ALIASES.items():

        escaped_alias = re.escape(alias)

        # C alias requires special boundary
        if alias == "c":

            pattern = r"(?<![a-z0-9+#])c(?![a-z0-9+#])"

        # C++ alias requires special boundary
        elif alias == "c++":

            pattern = r"(?<![a-z0-9])c\+\+(?![a-z0-9])"

        else:

            pattern = (
                r"(?<![a-z0-9])"
                + escaped_alias
                + r"(?![a-z0-9])"
            )


        if re.search(pattern, text_lower):

            found_skills.add(standard_skill)


    # --------------------------------------------------
    # REMOVE DUPLICATES
    # --------------------------------------------------

    # NLP and Natural Language Processing
    # are treated as the same skill.
    found_skills.discard("Natural Language Processing")


    # --------------------------------------------------
    # SORT SKILLS
    # --------------------------------------------------

    return sorted(found_skills)