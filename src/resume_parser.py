import pdfplumber
import docx
import re

def extract_text(fp):
    """
    PDF, DOCX ya TXT file se text nikalta hai.
    fp = Streamlit ka uploaded file ya file path
    """
    text = ""

    # File ka naam pata karna taaki pata chale PDF hai ya DOCX
    try:
        filename = fp.name.lower()
    except AttributeError:
        filename = str(fp).lower()

    # 1. Agar PDF hai
    if filename.endswith(".pdf"):
        with pdfplumber.open(fp) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text

    # 2. Agar DOCX hai
    if filename.endswith(".docx"):
        doc = docx.Document(fp)
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text

    # 3. Agar TXT hai
    if filename.endswith(".txt"):
        return fp.read().decode("utf-8", errors="ignore")

    # 4. Agar kuch samajh na aaye to PDF maan ke try karo
    try:
        with pdfplumber.open(fp) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text
    except Exception:
        return ""

def extract_email(text):
    """Resume se email nikalne ke liye"""
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    if emails:
        return emails[0]
    return ""

def extract_phone(text):
    """Resume se phone number nikalne ke liye"""
    phones = re.findall(r"\+?\d[\d\s-]{8,}\d", text)
    if phones:
        return phones[0]
    return ""

def extract_skills(text, skills_list):
    """Resume me kaunsi skills hai ye check karne ke liye"""
    found_skills = []
    text_lower = text.lower()
    for skill in skills_list:
        if skill.lower() in text_lower:
            found_skills.append(skill)
    return found_skills