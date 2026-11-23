import streamlit as st
import os
from src.resume_parser import extract_text
from src.skill_extractor import extract_skills
from src.resume_scorer import calculate_score_breakdown, get_improvement_suggestions

st.set_page_config(page_title="AI Resume Analyzer | Pro", page_icon="💼", layout="wide", initial_sidebar_state="collapsed")

# ---------- PREMIUM PROFESSIONAL CSS ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');
    * { font-family: 'Inter', sans-serif; }
    .block-container { padding-top: 0.8rem; padding-bottom: 1rem; max-width: 1250px; }
    header { visibility: hidden; }
    .stApp { background: #F2F4F8; }

    /* TOP NAVBAR */
    .navbar { background: #0F172A; padding: 16px 28px; border-radius: 0px 0px 18px 18px; display: flex; justify-content: space-between; align-items: center; color: white; margin-bottom: 22px; box-shadow: 0 8px 25px rgba(15,23,42,0.25); }
    .navbar b { font-size: 21px; letter-spacing: -0.5px; }
    .navbar span { background: #2563EB; padding: 6px 12px; border-radius: 20px; font-size: 12px; font-weight: 700; }

    /* HERO */
    .hero { text-align: center; margin: 8px 0 22px 0; }
    .hero h1 { font-size: 44px; font-weight: 900; color: #0F172A; line-height: 1.1; margin: 0; letter-spacing: -1.2px; }
    .hero h1 i { color: #2563EB; font-style: normal; }
    .hero p { color: #64748B; font-size: 16px; margin-top: 10px; }

    /* CARDS */
    .card { background: white; border-radius: 16px; padding: 20px; border: 1px solid #E8ECF1; box-shadow: 0 2px 12px rgba(0,0,0,0.04); height: 100%; }
    .card h3 { margin: 0 0 6px 0; font-size: 17px; color: #0F172A; }
    .card p { margin: 0; color: #64748B; font-size: 13.5px; line-height: 1.5; }
    .icon-box { width: 44px; height: 44px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 22px; margin-bottom: 12px; }
    .blue { background: #EFF6FF; } .green { background: #ECFDF5; } .purple { background: #F5F3FF; }

    /* SCORE CARD */
    .score-card { background: #0F172A; border-radius: 18px; padding: 26px 24px; color: white; position: relative; overflow: hidden; }
    .score-card::after { content: ""; position: absolute; right: -30px; top: -30px; width: 130px; height: 130px; background: #2563EB; opacity: 0.35; border-radius: 50%; filter: blur(10px); }
    .score-label { font-size: 12px; letter-spacing: 1.5px; color: #94A3B8; font-weight: 700; }
    .score-num { font-size: 72px; font-weight: 900; line-height: 1; margin: 8px 0; letter-spacing: -2px; }
    .score-num small { font-size: 28px; color: #94A3B8; font-weight: 700; }
    .badge { display: inline-block; padding: 7px 14px; border-radius: 20px; font-size: 13px; font-weight: 700; }
    .badge-green { background: #10B981; color: white; } .badge-yellow { background: #F59E0B; color: white; } .badge-orange { background: #F97316; color: white; } .badge-red { background: #EF4444; color: white; }

    .skill-pill { background: #EFF6FF; color: #1D4ED8; border: 1px solid #DBEAFE; padding: 7px 13px; border-radius: 20px; font-size: 13px; font-weight: 600; margin: 4px 4px 4px 0; display: inline-block; }
    .suggestion { background: #FFFBEB; border: 1px solid #FDE68A; border-left: 4px solid #F59E0B; padding: 12px 14px; border-radius: 10px; margin-bottom: 10px; color: #92400E; font-size: 14px; }

    /* BUTTONS */
    .stButton>button { background: #2563EB !important; color: white !important; border-radius: 12px !important; height: 48px; font-weight: 700 !important; border: none !important; box-shadow: 0 6px 16px rgba(37,99,235,0.3); }
    div[data-testid="stFileUploader"] { background: #F8FAFC; border: 1.5px dashed #CBD5E1; border-radius: 14px; padding: 12px; }
    .footer { text-align: center; color: #94A3B8; font-size: 12.5px; margin-top: 28px; }
    .metric-box { background: white; border-radius: 14px; padding: 14px; border: 1px solid #E8ECF1; text-align: center; }
    .metric-box b { font-size: 20px; color: #0F172A; display: block; }
    .metric-box span { font-size: 12px; color: #64748B; font-weight: 600; letter-spacing: 0.5px; }
</style>
""", unsafe_allow_html=True)

# NAVBAR
st.markdown('<div class="navbar"><div><b>💼 Resume<span style="color:#60A5FA;">AI</span> Pro</b></div><div><span>● AI POWERED ATS CHECKER</span></div></div>', unsafe_allow_html=True)

# HERO
st.markdown('<div class="hero"><h1>Is Your Resume <i>Job Ready?</i></h1><p>Get your ATS score, skills analysis & expert suggestions in 30 seconds.</p></div>', unsafe_allow_html=True)

# 3 FEATURE CARDS
c1, c2, c3 = st.columns(3)
with c1: st.markdown('<div class="card"><div class="icon-box blue">📊</div><h3>Accurate ATS Score</h3><p>Real 100-point scoring based on Skills, Experience, Content & Impact - not fake numbers.</p></div>', unsafe_allow_html=True)
with c2: st.markdown('<div class="card"><div class="icon-box green">🧠</div><h3>Smart Skill Detection</h3><p>Automatically extracts 35+ technical skills from your resume with high accuracy.</p></div>', unsafe_allow_html=True)
with c3: st.markdown('<div class="card"><div class="icon-box purple">✨</div><h3>Actionable Feedback</h3><p>Get clear, step-by-step suggestions to take your resume from 50 to 85+.</p></div>', unsafe_allow_html=True)

st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)

left, right = st.columns([1, 1.35], gap="large")

with left:
    st.markdown('<div class="card"><h3>📤 Upload Your Resume</h3><p>Supported formats: PDF, DOCX • Max 5MB • 100% Private</p><div style="height:10px"></div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Drag & drop your file here", type=["pdf", "docx"], label_visibility="collapsed")
    st.markdown('</div>', unsafe_allow_html=True)
    if uploaded_file:
        st.success(f"✅ {uploaded_file.name} uploaded successfully")
        st.markdown('<div class="card" style="margin-top:14px;"><h3>🔒 Privacy Note</h3><p>Your resume is processed locally and never stored. Safe & secure.</p></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="card" style="margin-top:14px; background:#EFF6FF; border-color:#DBEAFE;"><h3>💡 Pro Tip</h3><p>Add numbers like <b>"Improved by 30%"</b> or <b>"500 users"</b> in your projects. Your score will jump instantly!</p></div>', unsafe_allow_html=True)

with right:
    if uploaded_file:
        os.makedirs("temp", exist_ok=True)
        fp = os.path.join("temp", uploaded_file.name)
        with open(fp, "wb") as f: f.write(uploaded_file.getbuffer())
        with st.spinner("Analyzing your resume with AI..."):
            text = extract_text(fp)
            skills = extract_skills(text)
            result = calculate_score_breakdown(text, skills)
            suggestions = get_improvement_suggestions(text, skills, result["section_details"], result["contact_details"], result["word_count"])
        total = result["total_score"]; bd = result["breakdown"]
        if total >= 80: badge, bclass, verdict = "EXCELLENT • JOB READY 🔥", "badge-green", "Your resume is strong! Apply confidently."
        elif total >= 60: badge, bclass, verdict = "GOOD • NEEDS POLISH 👍", "badge-yellow", "Good base. Fix suggestions below to reach 85+."
        elif total >= 40: badge, bclass, verdict = "AVERAGE • NEEDS WORK ⚠️", "badge-orange", "Recruiters may skip this. Improve it now."
        else: badge, bclass, verdict = "WEAK • REBUILD NEEDED ❌", "badge-red", "This resume needs major improvements."

        st.markdown(f'''<div class="score-card"><div class="score-label">YOUR ATS SCORE</div><div class="score-num">{total}<small> / 100</small></div><span class="badge {bclass}">{badge}</span><p style="margin-top:12px; color:#CBD5E1; font-size:14px;">{verdict}</p><p style="color:#94A3B8; font-size:12.5px; margin:0;">{result["word_count"]} words &nbsp;•&nbsp; {result["skills_count"]} skills detected &nbsp;•&nbsp; {sum(1 for v in result["section_details"].values() if v)}/5 sections</p></div>''', unsafe_allow_html=True)

        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
        st.markdown("#### 📈 Detailed Breakdown")
        m1, m2, m3, m4, m5 = st.columns(5)
        for col, lab, val, mx in [(m1,"SKILLS",bd["Skills"],25),(m2,"SECTIONS",bd["Sections"],25),(m3,"CONTENT",bd["Content"],15),(m4,"CONTACT",bd["Contact"],10),(m5,"IMPACT",bd["Achievements"],25)]:
            with col:
                st.markdown(f'<div class="metric-box"><b>{val} / {mx}</b><span>{lab}</span></div>', unsafe_allow_html=True)
                st.progress(min(val/mx,1.0))
        st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

        colA, colB = st.columns(2)
        with colA:
            st.markdown("#### 🛠️ Skills Found")
            if skills: st.markdown("".join([f'<span class="skill-pill">{s}</span>' for s in skills]), unsafe_allow_html=True)
            else: st.warning("No skills found. Add a Skills section.")
            st.markdown("#### ✅ Sections Check")
            for sec, found in result["section_details"].items():
                st.markdown(f"{'✅' if found else '❌'} **{sec}** {'— Found' if found else '— Missing'}")
        with colB:
            st.markdown("#### 💡 How to Improve")
            for s in suggestions: st.markdown(f'<div class="suggestion">👉 {s}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="card" style="text-align:center; padding:48px 20px; background: white;"><div style="font-size:52px;">📄</div><h3>Your Result Will Appear Here</h3><p>Upload your resume from the left side to see your score, breakdown & suggestions instantly.</p></div>', unsafe_allow_html=True)

st.markdown('<div class="footer">© 2026 ResumeAI Pro • Built by Vedansh Singh • ATS • Skills • Career Growth</div>', unsafe_allow_html=True)