import re

def calculate_score_breakdown(text, skills):
    text_lower = text.lower()
    words = text.split()
    word_count = len(words)
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    # ---------------- 1. SKILLS: 25 Marks (Correct Logic) ----------------
    # Sirf count nahi, quality bhi - kitne unique skills hain
    unique_skills = set(str(s).strip().lower() for s in skills if str(s).strip())
    skills_count = len(unique_skills)

    if skills_count == 0:
        skill_score = 0
    elif skills_count <= 3:
        skill_score = skills_count * 3  # 3, 6, 9
    elif skills_count <= 7:
        skill_score = 9 + (skills_count - 3) * 2  # 11, 13, 15, 17
    elif skills_count <= 12:
        skill_score = 17 + (skills_count - 7) * 1.2  # 18.2 - 23
    else:
        skill_score = min(23 + (skills_count - 12) * 0.3, 25)
    skill_score = round(skill_score, 1)

    # ---------------- 2. SECTIONS: 25 Marks (Content ke saath) ----------------
    # Sirf heading hone se number nahi, uske neeche content bhi hona chahiye
    def get_section_content(keywords):
        # Section ka text kitna lamba hai
        for i, line in enumerate(lines):
            line_lower = line.lower()
            if any(k in line_lower for k in keywords):
                # Us line ke baad ki 8 lines lo
                content = " ".join(lines[i+1 : i+9])
                return content
        return ""

    sections_check = {
        "Profile / Summary": ["professional summary", "profile", "summary", "career objective", "objective", "about me"],
        "Education": ["education", "academic", "university", "college", "b.tech", "bachelor"],
        "Experience": ["experience", "internship", "work experience", "professional experience", "employment"],
        "Projects": ["projects", "project"],
        "Skills": ["technical skills", "skills", "tech stack"]
    }

    section_details = {}
    section_score = 0
    for name, keywords in sections_check.items():
        content = get_section_content(keywords)
        word_len = len(content.split())
        if word_len >= 20:
            # Heading + accha content = 5 full
            section_details[name] = True
            section_score += 5
        elif word_len >= 5:
            # Heading hai par content bahut kam hai = 2.5
            section_details[name] = True
            section_score += 2.5
        elif word_len > 0:
            # Sirf heading hai = 1
            section_details[name] = True
            section_score += 1
        else:
            section_details[name] = False

    section_score = round(section_score, 1)

    # ---------------- 3. CONTENT / LENGTH: 15 Marks (ATS Standard) ----------------
    # Best resume 450-700 words ka hota hai. Bahut chota ya bahut bada dono galat hai.
    if 450 <= word_count <= 700:
        content_score = 15
    elif 350 <= word_count < 450:
        content_score = 12 + (word_count - 350) * 0.03
    elif 700 < word_count <= 900:
        content_score = 15 - (word_count - 700) * 0.02
    elif 200 <= word_count < 350:
        content_score = 7 + (word_count - 200) * 0.033
    elif 100 <= word_count < 200:
        content_score = 3 + (word_count - 100) * 0.04
    elif word_count > 900:
        content_score = 8  # Bahut lamba
    else:
        content_score = word_count * 0.03
    content_score = round(min(max(content_score, 0), 15), 1)

    # ---------------- 4. CONTACT: 10 Marks ----------------
    email_found = bool(re.search(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", text))
    phone_found = bool(re.search(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)", text))
    # LinkedIn / GitHub hona bhi ek plus hai
    linkedin_found = "linkedin" in text_lower
    github_found = "github" in text_lower

    contact_details = {"email": email_found, "phone": phone_found}
    contact_score = (4 if email_found else 0) + (4 if phone_found else 0) + (1 if linkedin_found else 0) + (1 if github_found else 0)

    # ---------------- 5. ACHIEVEMENTS / IMPACT: 25 Marks (Sabse Important) ----------------
    # Ye hi asli score banata hai - kya tumne kuch kiya hai ya sirf likha hai
    action_verbs = ["developed", "built", "designed", "created", "implemented", "managed", "analyzed", "improved", "automated", "deployed", "led", "achieved", "optimized", "reduced", "increased", "delivered", "launched", "designed"]
    action_count = sum(len(re.findall(r"\b" + verb + r"\b", text_lower)) for verb in action_verbs)

    # Quantified results - jaise 30%, 500 users, 10 projects
    quantified_count = len(re.findall(r"\b\d+(?:\.\d+)?\s*(?:%|percent|users|clients|projects|months|years|hours|days|rs|inr|lakh)\b", text_lower))

    # Bullet points - acchi formatting
    bullet_count = len(re.findall(r"[•\-\*]\s", text))

    # Action verbs: max 10
    action_part = min(action_count * 1.0, 10)
    # Numbers: max 10
    quantified_part = min(quantified_count * 2.0, 10)
    # Bullets: max 5
    bullet_part = min(bullet_count * 0.5, 5)

    impact_score = round(min(action_part + quantified_part + bullet_part, 25), 1)

    total_score = min(round(skill_score + section_score + content_score + contact_score + impact_score), 100)

    return {
        "total_score": total_score,
        "breakdown": {"Skills": skill_score, "Sections": section_score, "Content": content_score, "Contact": contact_score, "Achievements": impact_score},
        "section_details": section_details,
        "contact_details": contact_details,
        "word_count": word_count,
        "skills_count": skills_count
    }

def calculate_resume_score(text, skills):
    return calculate_score_breakdown(text, skills)["total_score"]

def get_improvement_suggestions(text, skills, section_details, contact_details, word_count):
    suggestions = []
    text_lower = text.lower()

    if not section_details.get("Profile / Summary"):
        suggestions.append("Add a professional Profile / Summary at the top - 2-3 lines me tum kya karte ho aur kya chahte ho.")
    if not section_details.get("Education"):
        suggestions.append("Add Education section with degree, university and year.")
    if not section_details.get("Experience"):
        suggestions.append("Add Internship / Experience - sirf naam mat likho, kya banaya aur kya result aaya ye likho.")
    if not section_details.get("Projects"):
        suggestions.append("Add 2-3 Projects with technologies, tumhara role aur result.")
    if len(skills) < 5:
        suggestions.append(f"Tumhare paas sirf {len(skills)} skills mili. Kam se kam 8-10 relevant skills add karo.")
    if not contact_details.get("email"):
        suggestions.append("Add professional email address.")
    if not contact_details.get("phone"):
        suggestions.append("Add valid 10-digit phone number.")
    if word_count < 300:
        suggestions.append("Resume bahut chota hai. Projects aur Experience me detail add karo. Ideal length 450-700 words hai.")
    elif word_count > 900:
        suggestions.append("Resume bahut lamba hai. Short aur to-the-point rakho. Ideal length 450-700 words hai.")

    if not re.search(r"\b\d+\s*(%|percent|users|projects)\b", text_lower):
        suggestions.append("Numbers add karo - jaise '30% fast kiya' ya '500 users ke liye banaya'. Bina numbers ke Achievements score nahi badhega.")

    if not suggestions:
        suggestions.append("Resume structure accha hai. Ab har project me numbers aur action verbs add karo taaki score 85+ jaye.")

    return suggestions