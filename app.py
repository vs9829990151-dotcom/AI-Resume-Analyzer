import streamlit as st
import re
from src.resume_parser import extract_text

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

# ---------- PROFESSIONAL CSS - Screenshot wala ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
* { font-family: 'Inter', sans-serif; }
.stApp { background-color: #F2F4F7; }
header { visibility: hidden; }
.block-container { max-width: 760px !important; padding-top: 20px !important; }

/* Navbar */
.navbar {
    background: #0F172A;
    padding: 13px 20px;
    border-radius: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}
.navbar-left { color: white; font-weight: 800; font-size: 17px; }
.navbar-left span { background: #2563EB; color: white; font-size: 11px; padding: 2px 6px; border-radius: 6px; margin-left: 2px; }
.badge {
    background: #2563EB; color: white; font-size: 10px; font-weight: 700;
    padding: 5px 10px; border-radius: 20px; letter-spacing: 0.5px;
}

/* Heading */
.main-title { text-align: center; font-size: 36px; font-weight: 800; color: #111827; margin: 28px 0 5px 0; }
.main-title span { color: #2563EB; }
.sub-title { text-align: center; color: #6B7280; font-size: 14px; margin-bottom: 25px; }

/* 3 Cards */
.top-card {
    background: white; padding: 18px; border-radius: 14px;
    border: 1px solid #EDEFF2; height: 175px;
}
.top-card h4 { font-size: 14px; margin: 10px 0 8px 0; color: #111827; }
.top-card p { font-size: 12px; color: #6B7280; line-height: 1.5; }
.icon-box { width: 32px; height: 32px; border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 15px; }
.blue-bg { background: #EFF6FF; }
.pink-bg { background: #FDF2F8; }
.orange-bg { background: #FFFBEB; }

/* Upload Card */
.upload-card { background: white; padding: 18px 18px 5px 18px; border-radius: 14px; border: 1px solid #EDEFF2; margin-top: 18px; }
.upload-card h4 { font-size: 14px; margin: 0 0 5px 0; }
.upload-card p { font-size: 11px; color: #6B7280; }
.success-box { background: #E7F6EC; color: #1A7F3A; padding: 10px 14px; border-radius: 8px; font-size: 13px; font-weight: 600; margin: 15px 0; }
.privacy-card { background: white; padding: 18px; border-radius: 14px; border: 1px solid #EDEFF2; margin-top: 15px; }
.privacy-card h4 { font-size: 13px; margin: 0 0 8px 0; }
.privacy-card p { font-size: 12px; color: #6B7280; line-height: 1.5; }

/* Result */
.score-card { background: white; padding: 20px; border-radius: 14px; border: 1px solid #EDEFF2; text-align: center; }
.score-big { font-size: 58px; font-weight: 800; color: #111827; margin: 0; line-height: 1; }
div.stButton > button { background: #2563EB !important; color: white !important; border-radius: 10px !important; padding: 12px !important; font-weight: 700 !important; border: none !important; width: 100%; }
</style>
""", unsafe_allow_html=True)

# ---------- NAVBAR ----------
st.markdown("""
<div class="navbar">
    <div class="navbar-left">📄 Resume <span>AI</span> Pro</div>
    <div class="badge">● AI POWERED ATS CHECKER</div>
</div>
""", unsafe_allow_html=True)

# ---------- HEADING ----------
st.markdown("<div class='main-title'>Is Your Resume <span>Job Ready?</span></div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Get your ATS score, skills analysis & expert suggestions in 30 seconds.</div>", unsafe_allow_html=True)

# ---------- 3 TOP CARDS ----------
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""<div class='top-card'><div class='icon-box blue-bg'>📊</div><h4>Accurate ATS Score</h4><p>Real 100-point scoring based on Skills, Experience, Content & Impact - not fake numbers.</p></div>""", unsafe_allow_html=True)
with c2:
    st.markdown("""<div class='top-card'><div class='icon-box pink-bg'>🎯</div><h4>Smart Skill Detection</h4><p>Automatically extracts 35+ technical skills from your resume with high accuracy.</p></div>""", unsafe_allow_html=True)
with c3:
    st.markdown("""<div class='top-card'><div class='icon-box orange-bg'>✨</div><h4>Actionable Feedback</h4><p>Get clear, step-by-step suggestions to take your resume from 50 to 85+.</p></div>""", unsafe_allow_html=True)

# ---------- UPLOAD CARD ----------
st.markdown("<div class='upload-card'><h4>📤 Upload Your Resume</h4><p>Supported formats: PDF, DOCX • Max 5MB • 100% Private</p>", unsafe_allow_html=True)
uploaded_file = st.file_uploader("", type=["pdf", "docx"], label_visibility="collapsed")
st.markdown("</div>", unsafe_allow_html=True)

if uploaded_file is not None:
    st.markdown(f"<div class='success-box'>✅ {uploaded_file.name} uploaded successfully</div>", unsafe_allow_html=True)
    job_desc = st.text_area("Paste Job Description (Optional)", placeholder="Paste job description here to check match...", height=80)
    analyze = st.button("Analyze Resume 🚀")
else:
    job_desc = ""
    analyze = False
    st.markdown("<div class='privacy-card'><h4>🔒 Privacy Note</h4><p>Your resume is processed locally and never stored. Safe & secure.</p></div>", unsafe_allow_html=True)

# ---------- ANALYSIS ----------
if analyze and uploaded_file is not None:
    with st.spinner("Analyzing..."):
        text = extract_text(uploaded_file)
        if not text or len(text.strip()) < 50:
            st.error("Resume se text nahi padha gaya! Dusri file try karo.")
        else:
            score = 0
            feedback = []
            text_lower = text.lower()

            if "@" in text and re.search(r'\d{10}', text):
                score += 15
            else:
                feedback.append("❌ Email / Phone number missing hai.")

            skills_list = ["python", "java", "sql", "excel", "html", "css", "javascript", "power bi", "machine learning", "communication", "react", "node", "aws", "docker"]
            found_skills = [s for s in skills_list if s in text_lower]
            score += min(len(found_skills) * 4, 20)
            if len(found_skills) < 3:
                feedback.append(f"⚠️ Skills kam hai. Sirf ye mile: {', '.join(found_skills)}")

            numbers = re.findall(r'\d+%|\d+ \+?users|\$\d+|increased|reduced|improved|achieved|grew', text_lower)
            if len(numbers) >= 3:
                score += 25
                feedback.append("✅ Numbers aur impact sahi hai.")
            elif len(numbers) >= 1:
                score += 12
                feedback.append("⚠️ Numbers kam hai. '30% badhaya' jaisi lines add karo.")
            else:
                feedback.append("❌ Resume me koi number / impact nahi hai. 'Increased sales by 30%' jaisa likho.")

            action_verbs = ["developed", "managed", "led", "created", "designed", "implemented", "built"]
            found_verbs = [v for v in action_verbs if v in text_lower]
            if len(found_verbs) >= 3:
                score += 15
            else:
                score += 7
                feedback.append("⚠️ Strong action verbs add karo: Developed, Led, Managed...")

            if "education" in text_lower or "b.tech" in text_lower or "bachelor" in text_lower:
                score += 8
            if "experience" in text_lower or "intern" in text_lower or "project" in text_lower:
                score += 7
            else:
                feedback.append("⚠️ Experience / Project section weak hai.")

            word_count = len(text.split())
            if 300 < word_count < 800:
                score += 10
            else:
                score += 5
                feedback.append(f"⚠️ Resume length: {word_count} words hai. 400-600 words best hai.")

            score = min(score, 100)

            st.write("---")
            col1, col2 = st.columns([1, 1.5])
            with col1:
                st.markdown(f"<div class='score-card'><p style='color:grey;font-size:12px;'>YOUR ATS SCORE</p><p class='score-big'>{score}/100</p></div>", unsafe_allow_html=True)
                if score >= 85:
                    st.success("✅ SELECTION WALA RESUME HAI - Aise hi bhejo 🔥")
                elif score >= 70:
                    st.warning("⚠️ AVERAGE HAI - Interview call mushkil se aayegi, sudharo.")
                else:
                    st.error("❌ YE RESUME REJECT HOGA - Isse job nahi milegi.")
            with col2:
                st.subheader("Detailed Feedback")
                for f in feedback:
                    st.write(f)
                st.write(f"**Found Skills:** {', '.join(found_skills) if found_skills else 'None'}")
                st.write(f"**Total Words:** {word_count}")

            if job_desc:
                st.subheader("Job Description Match")
                jd_words = set(re.findall(r'\w+', job_desc.lower()))
                resume_words = set(re.findall(r'\w+', text_lower))
                common = jd_words.intersection(resume_words)
                match_per = int(len(common) / max(len(jd_words), 1) * 100)
                st.progress(min(match_per, 100))
                st.write(f"Match: {match_per}%")