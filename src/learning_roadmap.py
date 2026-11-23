LEARNING_ROADMAP = {
    "Python": {
        "Why": "Python is essential for Data Science, Machine Learning and automation.",
        "Topics": "Python basics, functions, OOP, file handling, NumPy, Pandas",
        "Priority": "High",
        "Estimated Time": "2-3 weeks"
    },
    "SQL": {
        "Why": "SQL is important for working with databases and extracting business data.",
        "Topics": "SELECT, WHERE, JOIN, GROUP BY, subqueries, window functions",
        "Priority": "High",
        "Estimated Time": "1-2 weeks"
    },
    "Pandas": {
        "Why": "Pandas is widely used for data cleaning and analysis.",
        "Topics": "DataFrame, Series, filtering, grouping, merging, data cleaning",
        "Priority": "High",
        "Estimated Time": "1 week"
    },
    "NumPy": {
        "Why": "NumPy provides the foundation for numerical computing in Python.",
        "Topics": "Arrays, indexing, slicing, broadcasting, mathematical operations",
        "Priority": "Medium",
        "Estimated Time": "4-5 days"
    },
    "Machine Learning": {
        "Why": "Machine Learning is a core skill for Data Science and AI roles.",
        "Topics": "Regression, classification, clustering, model evaluation, overfitting",
        "Priority": "High",
        "Estimated Time": "3-4 weeks"
    },
    "Scikit-learn": {
        "Why": "Scikit-learn is one of the most important Python libraries for Machine Learning.",
        "Topics": "Preprocessing, train-test split, pipelines, algorithms, evaluation",
        "Priority": "High",
        "Estimated Time": "1-2 weeks"
    },
    "Statistics": {
        "Why": "Statistics helps in understanding data and evaluating Machine Learning models.",
        "Topics": "Mean, median, variance, probability, distributions, hypothesis testing",
        "Priority": "High",
        "Estimated Time": "1-2 weeks"
    },
    "Feature Engineering": {
        "Why": "Feature engineering improves the quality and performance of ML models.",
        "Topics": "Feature selection, encoding, scaling, transformation, missing values",
        "Priority": "Medium",
        "Estimated Time": "1 week"
    },
    "TensorFlow": {
        "Why": "TensorFlow is useful for Deep Learning and neural network development.",
        "Topics": "Neural networks, tensors, CNN, model training, evaluation",
        "Priority": "Medium",
        "Estimated Time": "2-3 weeks"
    },
    "NLP": {
        "Why": "NLP is important for applications involving human language and text.",
        "Topics": "Tokenization, stemming, lemmatization, TF-IDF, embeddings",
        "Priority": "Medium",
        "Estimated Time": "2 weeks"
    },
    "Excel": {
        "Why": "Excel is widely used for data analysis and business reporting.",
        "Topics": "Formulas, pivot tables, charts, lookup functions, data cleaning",
        "Priority": "Medium",
        "Estimated Time": "1 week"
    },
    "Power BI": {
        "Why": "Power BI is useful for creating dashboards and business reports.",
        "Topics": "Data loading, Power Query, data modeling, DAX, dashboards",
        "Priority": "Medium",
        "Estimated Time": "1-2 weeks"
    },
    "Tableau": {
        "Why": "Tableau is a popular tool for data visualization and business intelligence.",
        "Topics": "Charts, dashboards, filters, calculated fields, storytelling",
        "Priority": "Low",
        "Estimated Time": "1-2 weeks"
    },
    "Git": {
        "Why": "Git is essential for version control and software development.",
        "Topics": "Repository, commit, branch, merge, push, pull, GitHub",
        "Priority": "Medium",
        "Estimated Time": "3-5 days"
    },
    "JavaScript": {
        "Why": "JavaScript is important for modern web development.",
        "Topics": "Variables, functions, DOM, events, APIs, asynchronous JavaScript",
        "Priority": "Medium",
        "Estimated Time": "2-3 weeks"
    },
    "HTML": {
        "Why": "HTML is the foundation of web pages and frontend development.",
        "Topics": "Elements, forms, tables, semantic HTML, accessibility",
        "Priority": "Low",
        "Estimated Time": "3-5 days"
    },
    "CSS": {
        "Why": "CSS is used to design and style web applications.",
        "Topics": "Selectors, box model, flexbox, grid, responsive design",
        "Priority": "Low",
        "Estimated Time": "1 week"
    },
    "Flask": {
        "Why": "Flask is useful for building lightweight Python web applications and APIs.",
        "Topics": "Routes, templates, forms, APIs, deployment",
        "Priority": "Medium",
        "Estimated Time": "1-2 weeks"
    },
    "Django": {
        "Why": "Django is a powerful Python framework for building scalable web applications.",
        "Topics": "Models, views, templates, URLs, forms, authentication",
        "Priority": "Low",
        "Estimated Time": "2-3 weeks"
    }
}


def normalize_skill_name(skill):
    aliases = {
        "python": "Python",
        "sql": "SQL",
        "pandas": "Pandas",
        "numpy": "NumPy",
        "ml": "Machine Learning",
        "machine learning": "Machine Learning",
        "scikit learn": "Scikit-learn",
        "scikit-learn": "Scikit-learn",
        "sklearn": "Scikit-learn",
        "statistics": "Statistics",
        "feature engineering": "Feature Engineering",
        "tensorflow": "TensorFlow",
        "nlp": "NLP",
        "excel": "Excel",
        "power bi": "Power BI",
        "powerbi": "Power BI",
        "tableau": "Tableau",
        "git": "Git",
        "github": "Git",
        "javascript": "JavaScript",
        "html": "HTML",
        "css": "CSS",
        "flask": "Flask",
        "django": "Django"
    }

    return aliases.get(
        skill.lower().strip(),
        skill
    )


def get_learning_roadmap(missing_skills):
    roadmap = []

    for skill in missing_skills:

        normalized_skill = normalize_skill_name(skill)

        if normalized_skill in LEARNING_ROADMAP:

            roadmap.append({
                "Skill": normalized_skill,
                "Why": LEARNING_ROADMAP[normalized_skill]["Why"],
                "Topics": LEARNING_ROADMAP[normalized_skill]["Topics"],
                "Priority": LEARNING_ROADMAP[normalized_skill]["Priority"],
                "Estimated Time": LEARNING_ROADMAP[normalized_skill]["Estimated Time"]
            })

    return roadmap