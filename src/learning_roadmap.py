# --------------------------------------------------
# PERSONALIZED LEARNING ROADMAP
# --------------------------------------------------

LEARNING_ROADMAP = {

    "Python": {
        "why": "Python is one of the most important skills for Data Science and AI roles.",
        "topics": [
            "Python basics",
            "Functions and OOP",
            "File handling",
            "Exception handling",
            "Working with libraries"
        ],
        "priority": "High",
        "time": "2-3 weeks"
    },

    "SQL": {
        "why": "SQL is essential for working with databases and extracting data.",
        "topics": [
            "SELECT queries",
            "WHERE and GROUP BY",
            "JOINs",
            "Subqueries",
            "Window functions"
        ],
        "priority": "High",
        "time": "1-2 weeks"
    },

    "Pandas": {
        "why": "Pandas is widely used for data cleaning and data analysis.",
        "topics": [
            "DataFrames",
            "Data cleaning",
            "Filtering",
            "Grouping",
            "Data aggregation"
        ],
        "priority": "High",
        "time": "1 week"
    },

    "NumPy": {
        "why": "NumPy is widely used for numerical computing in Python.",
        "topics": [
            "Arrays",
            "Indexing",
            "Vectorization",
            "Mathematical operations",
            "Linear algebra basics"
        ],
        "priority": "Medium",
        "time": "4-7 days"
    },

    "Machine Learning": {
        "why": "Machine Learning is a core requirement for Data Scientist and ML Engineer roles.",
        "topics": [
            "Supervised learning",
            "Unsupervised learning",
            "Regression",
            "Classification",
            "Model evaluation"
        ],
        "priority": "Very High",
        "time": "3-4 weeks"
    },

    "Scikit-learn": {
        "why": "Scikit-learn is one of the most commonly used Python libraries for machine learning.",
        "topics": [
            "Data preprocessing",
            "Train-test split",
            "Classification",
            "Regression",
            "Model evaluation"
        ],
        "priority": "High",
        "time": "1-2 weeks"
    },

    "Statistics": {
        "why": "Statistics helps you understand data and evaluate machine learning models.",
        "topics": [
            "Mean, median and mode",
            "Probability",
            "Variance and standard deviation",
            "Correlation",
            "Hypothesis testing"
        ],
        "priority": "High",
        "time": "1-2 weeks"
    },

    "Feature Engineering": {
        "why": "Feature engineering helps improve machine learning model performance.",
        "topics": [
            "Feature selection",
            "Encoding categorical data",
            "Feature scaling",
            "Handling missing values",
            "Feature transformation"
        ],
        "priority": "High",
        "time": "1 week"
    },

    "TensorFlow": {
        "why": "TensorFlow is useful for developing deep learning and neural network models.",
        "topics": [
            "Tensors",
            "Neural networks",
            "Training models",
            "Loss functions",
            "Model evaluation"
        ],
        "priority": "Medium",
        "time": "2-3 weeks"
    },

    "NLP": {
        "why": "NLP is important for applications involving text, language and conversational AI.",
        "topics": [
            "Text preprocessing",
            "Tokenization",
            "Stemming and lemmatization",
            "TF-IDF",
            "Text classification"
        ],
        "priority": "High",
        "time": "2-3 weeks"
    },

    "Excel": {
        "why": "Excel is widely used for data analysis and business reporting.",
        "topics": [
            "Formulas",
            "Functions",
            "Pivot tables",
            "Charts",
            "Data cleaning"
        ],
        "priority": "Medium",
        "time": "1 week"
    },

    "Power BI": {
        "why": "Power BI is useful for creating interactive dashboards and business reports.",
        "topics": [
            "Data import",
            "Data transformation",
            "Data modeling",
            "DAX basics",
            "Dashboard creation"
        ],
        "priority": "High",
        "time": "1-2 weeks"
    },

    "Tableau": {
        "why": "Tableau is a popular business intelligence and data visualization platform.",
        "topics": [
            "Data connection",
            "Charts",
            "Filters",
            "Dashboards",
            "Interactive reports"
        ],
        "priority": "Medium",
        "time": "1-2 weeks"
    },

    "Git": {
        "why": "Git is important for version control and collaborative software development.",
        "topics": [
            "Repositories",
            "Commit",
            "Branch",
            "Merge",
            "Pull and push"
        ],
        "priority": "Medium",
        "time": "3-5 days"
    },

    "JavaScript": {
        "why": "JavaScript is essential for modern frontend web development.",
        "topics": [
            "Variables",
            "Functions",
            "DOM",
            "Events",
            "Async JavaScript"
        ],
        "priority": "High",
        "time": "2-3 weeks"
    },

    "HTML": {
        "why": "HTML provides the structure of web pages.",
        "topics": [
            "Semantic HTML",
            "Forms",
            "Tables",
            "Links",
            "Accessibility basics"
        ],
        "priority": "Medium",
        "time": "3-5 days"
    },

    "CSS": {
        "why": "CSS is used to design and style web applications.",
        "topics": [
            "Selectors",
            "Flexbox",
            "Grid",
            "Responsive design",
            "Animations"
        ],
        "priority": "Medium",
        "time": "1 week"
    },

    "Flask": {
        "why": "Flask can be used to build lightweight Python web applications and APIs.",
        "topics": [
            "Routes",
            "HTTP methods",
            "Templates",
            "REST APIs",
            "Deployment basics"
        ],
        "priority": "Medium",
        "time": "1-2 weeks"
    },

    "Django": {
        "why": "Django is a powerful Python framework for developing scalable web applications.",
        "topics": [
            "Models",
            "Views",
            "URLs",
            "Templates",
            "Django REST basics"
        ],
        "priority": "Medium",
        "time": "2-3 weeks"
    }
}


# --------------------------------------------------
# GET LEARNING ROADMAP
# --------------------------------------------------

def get_learning_roadmap(missing_skills):

    roadmap = []

    for skill in missing_skills:

        if skill in LEARNING_ROADMAP:

            roadmap.append({

                "Skill": skill,

                "Why": LEARNING_ROADMAP[
                    skill
                ]["why"],

                "Topics": LEARNING_ROADMAP[
                    skill
                ]["topics"],

                "Priority": LEARNING_ROADMAP[
                    skill
                ]["priority"],

                "Estimated Time": LEARNING_ROADMAP[
                    skill
                ]["time"]

            })
