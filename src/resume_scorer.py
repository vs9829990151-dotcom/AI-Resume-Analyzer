# --------------------------------------------------
# RESUME SCORING ENGINE
# --------------------------------------------------


def calculate_score_breakdown(text, skills):

    text_lower = text.lower()

    # --------------------------------------------------
    # 1. SKILLS SCORE
    # Maximum: 40
    # --------------------------------------------------

    skill_score = min(
        len(skills) * 3,
        40
    )


    # --------------------------------------------------
    # 2. SECTION SCORE
    # Maximum: 30
    # --------------------------------------------------

    sections = {

        "Profile / Summary": [
            "profile",
            "summary",
            "objective"
        ],

        "Education": [
            "education"
        ],

        "Experience": [
            "experience",
            "internship",
            "work experience"
        ],

        "Projects": [
            "project",
            "projects"
        ],

        "Skills": [
            "technical skills",
            "skills"
        ]
    }


    section_score = 0

    section_details = {}


    for section_name, keywords in sections.items():

        found = any(
            keyword in text_lower
            for keyword in keywords
        )

        if found:

            section_score += 6

            section_details[
                section_name
            ] = True

        else:

            section_details[
                section_name
            ] = False


    section_score = min(
        section_score,
        30
    )


    # --------------------------------------------------
    # 3. CONTENT SCORE
    # Maximum: 20
    # --------------------------------------------------

    word_count = len(
        text.split()
    )


    if word_count >= 300:

        content_score = 20

    elif word_count >= 200:

        content_score = 15

    elif word_count >= 100:

        content_score = 10

    else:

        content_score = 5


    # --------------------------------------------------
    # 4. CONTACT INFORMATION
    # Maximum: 10
    # --------------------------------------------------

    contact_score = 0

    contact_details = {}


    # Email

    if "@" in text:

        contact_score += 5

        contact_details[
            "Email"
        ] = True

    else:

        contact_details[
            "Email"
        ] = False


    # Numbers / Phone

    if any(
        char.isdigit()
        for char in text
    ):

        contact_score += 5

        contact_details[
            "Phone / Number"
        ] = True

    else:

        contact_details[
            "Phone / Number"
        ] = False


    # --------------------------------------------------
    # FINAL SCORE
    # --------------------------------------------------

    total_score = (
        skill_score
        +
        section_score
        +
        content_score
        +
        contact_score
    )


    total_score = min(
        total_score,
        100
    )


    # --------------------------------------------------
    # RETURN BREAKDOWN
    # --------------------------------------------------

    return {

        "Total Score": total_score,

        "Skills Score": skill_score,

        "Section Score": section_score,

        "Content Score": content_score,

        "Contact Score": contact_score,

        "Section Details":
            section_details,

        "Contact Details":
            contact_details,

        "Word Count":
            word_count,

        "Skills Count":
            len(skills)
    }


# --------------------------------------------------
# RESUME SCORE
# --------------------------------------------------

def calculate_resume_score(text, skills):

    breakdown = calculate_score_breakdown(
        text,
        skills
    )

    return breakdown[
        "Total Score"
    ]


# --------------------------------------------------
# IMPROVEMENT SUGGESTIONS
# --------------------------------------------------

def get_improvement_suggestions(
    text,
    skills
):

    breakdown = calculate_score_breakdown(
        text,
        skills
    )

    suggestions = []

    text_lower = text.lower()


    # --------------------------------------------------
    # PROFILE
    # --------------------------------------------------

    if not any(
        keyword in text_lower
        for keyword in [
            "profile",
            "summary",
            "objective"
        ]
    ):

        suggestions.append(
            "Add a professional profile summary "
            "at the beginning of your resume."
        )


    # --------------------------------------------------
    # EDUCATION
    # --------------------------------------------------

    if not any(
        keyword in text_lower
        for keyword in [
            "education"
        ]
    ):

        suggestions.append(
            "Add a clear Education section "
            "with your degree and university."
        )


    # --------------------------------------------------
    # EXPERIENCE
    # --------------------------------------------------

    if not any(
        keyword in text_lower
        for keyword in [
            "experience",
            "internship",
            "work experience"
        ]
    ):

        suggestions.append(
            "Add internship or work experience "
            "with measurable achievements."
        )


    # --------------------------------------------------
    # PROJECTS
    # --------------------------------------------------

    if "project" not in text_lower:

        suggestions.append(
            "Add relevant technical projects "
            "with technologies and your contribution."
        )


    # --------------------------------------------------
    # SKILLS
    # --------------------------------------------------

    if len(skills) < 5:

        suggestions.append(
            "Add more relevant technical skills "
            "that match your target job role."
        )


    # --------------------------------------------------
    # EMAIL
    # --------------------------------------------------

    if "@" not in text:

        suggestions.append(
            "Add a professional email address."
        )


    # --------------------------------------------------
    # CONTENT LENGTH
    # --------------------------------------------------

    word_count = breakdown[
        "Word Count"
    ]


    if word_count < 100:

        suggestions.append(
            "Your resume contains very little "
            "content. Add relevant projects, "
            "skills and experience."
        )

    elif word_count > 900:

        suggestions.append(
            "Your resume may be too lengthy. "
            "Try keeping it concise and focused."
        )


    # --------------------------------------------------
    # GENERAL RESULT
    # --------------------------------------------------

    if not suggestions:

        suggestions.append(
            "Your resume structure looks good. "
            "Keep improving your skills and "
            "add measurable achievements."
        )


    return suggestions