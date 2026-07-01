import streamlit as st
import sqlite3
import hashlib
import pandas as pd
import base64
import os
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

# ==========================
# Page Config (MUST BE FIRST)
# ==========================
st.set_page_config(
    page_title="AI Resume Builder",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed" 
)

# ==========================
# Custom Module Imports
# ==========================
from modules.pdf_generator import generate_resume
from modules.resume_analyzer import extract_text
from modules.ats_score import calculate_ats_score
from modules.jd_matcher import match_resume_with_jd
from modules.json_storage import add_record, get_records, clear_records
from modules.resume_preview import show_pdf
from modules.skill_recommender import recommend_skills, recommend_projects, recommend_certifications, recommend_resume_content

# ==========================
# Load Environment Variables & GROQ Setup
# ==========================
load_dotenv()

# 🚀 SECURE GROQ AI FUNCTION (Pure .env Mode) 🚀
def call_groq_ai(prompt):
    # .env file se secure tareeke se key read karna
    groq_api_key = os.getenv("GROQ_API_KEY")
    
    if not groq_api_key: 
        return "⚠️ Error: GROQ_API_KEY is missing in your .env file. Please check your setup."
        
    try:
        # API Key variable pass kiya gaya hai, koi hardcoding nahi hai
        client = Groq(api_key=groq_api_key)
        
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant", 
            temperature=0.7,
        )
        return chat_completion.choices[0].message.content
    except Exception as e: 
        return f"System Error: {str(e)}"

# ==========================
# Database & Hashing Functions
# ==========================
def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (name TEXT, email TEXT PRIMARY KEY, password TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    try:
        c.execute('ALTER TABLE users ADD COLUMN created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP')
    except sqlite3.OperationalError:
        pass 
    conn.commit()
    conn.close()

init_db()

def get_base64(file_path):
    if not os.path.exists(file_path):
        return None
    with open(file_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

# ==========================
# Session State Initialization 
# ==========================
if "logged_in" not in st.session_state: st.session_state.logged_in = False
if "user_name" not in st.session_state: st.session_state.user_name = ""
if "user_email" not in st.session_state: st.session_state.user_email = ""
if "page" not in st.session_state: st.session_state.page = "🏠 Home"
if "resume_history" not in st.session_state: st.session_state.resume_history = []
if "profile_details" not in st.session_state: st.session_state.profile_details = {"phone": "", "address": "", "linkedin": "", "github": ""}
if "ats_scores" not in st.session_state: st.session_state.ats_scores = {}
if "auto_summary" not in st.session_state: st.session_state.auto_summary = ""
if "auto_project" not in st.session_state: st.session_state.auto_project = ""
if "ai_improver_results" not in st.session_state: st.session_state.ai_improver_results = None

# ==========================
# GLOBAL CSS
# ==========================
st.markdown(
    """
    <style>
    [data-testid="stSidebar"], [data-testid="collapsedControl"] { display: none !important; }
    [data-testid="stAppViewContainer"], .stApp {
        background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%) !important;
        background-size: cover !important;
        background-attachment: fixed !important;
        color: #0f172a !important;
    }
    h1, h2, h3, h4, h5, p, label, span, div { color: #0f172a !important; }
    [data-testid="stForm"], .white-card {
        background: #ffffff !important;
        border-radius: 20px !important;
        border: 1px solid #cbd5e1 !important;
        padding: 2.5rem !important;
        box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05) !important;
    }
    .stTextInput input, .stTextArea textarea, .stSelectbox div {
        background-color: #f1f5f9 !important;
        color: #0f172a !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 10px !important;
    }
    .stButton>button {
        background: linear-gradient(90deg, #3b82f6, #2563eb) !important;
        color: white !important;
        font-weight: 600 !important;
        border-radius: 12px !important;
        border: none !important;
        transition: 0.3s !important;
        box-shadow: 0 4px 6px rgba(59, 130, 246, 0.3) !important;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(59, 130, 246, 0.4) !important;
    }
    .dash-card-btn > button {
        height: 100px !important;
        font-size: 18px !important;
        background: #ffffff !important;
        color: #0f172a !important;
        border: 2px solid #e2e8f0 !important;
        border-radius: 15px !important;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05) !important;
    }
    .dash-card-btn > button:hover {
        border-color: #3b82f6 !important;
        color: #3b82f6 !important;
        transform: translateY(-5px);
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ==========================
# 🔐 LOGIN PAGE
# ==========================
if not st.session_state.logged_in:
    logo = get_base64("assets/logo.png")
    st.markdown("<br>", unsafe_allow_html=True)
    
    if logo:
        st.markdown(f"""
        <div style='display: flex; justify-content: center; align-items: center; margin-bottom: 20px;'>
            <div style='background: white; padding: 20px; border-radius: 25px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); border: 1px solid #e2e8f0;'>
                <img src='data:image/png;base64,{logo}' width='80' style='display: block;'>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("<h1 style='text-align: center; font-size: 3.5rem;'>📄 AI Resume Builder</h1>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        auth_mode = st.radio("", ["Login", "Register"], horizontal=True, label_visibility="collapsed")
        
        if auth_mode == "Register":
            with st.form("register_form"):
                new_name = st.text_input("Full Name", placeholder="e.g. Rahul Kumar")
                new_email = st.text_input("Email", placeholder="e.g. rahul@example.com")
                new_password = st.text_input("Password", type="password")
                confirm_password = st.text_input("Confirm Password", type="password")
                
                submit_register = st.form_submit_button("Continue →", use_container_width=True)
                if submit_register:
                    if not new_name or not new_email or not new_password:
                        st.error("⚠️ Please fill all fields.")
                    elif new_password != confirm_password:
                        st.error("⚠️ Passwords do not match.")
                    else:
                        conn = sqlite3.connect('users.db')
                        c = conn.cursor()
                        c.execute("SELECT * FROM users WHERE email=?", (new_email,))
                        if c.fetchone():
                            st.warning("⚠️ Email already registered! Please go to Login.")
                        else:
                            hashed_pw = make_hashes(new_password)
                            c.execute("INSERT INTO users (name, email, password) VALUES (?,?,?)", (new_name, new_email, hashed_pw))
                            conn.commit()
                            st.success("✅ Account Created! Please switch to Login.")
                        conn.close()

        elif auth_mode == "Login":
            with st.form("login_form"):
                email = st.text_input("Email", placeholder="e.g. rahul@example.com")
                password = st.text_input("Password", type="password")
                
                submit_login = st.form_submit_button("🚀 Login Securely", use_container_width=True)
                if submit_login:
                    hashed_pw = make_hashes(password)
                    conn = sqlite3.connect('users.db')
                    c = conn.cursor()
                    c.execute("SELECT name, email FROM users WHERE email=? AND password=?", (email, hashed_pw))
                    result = c.fetchone()
                    conn.close()
                    
                    if result:
                        st.session_state.logged_in = True
                        st.session_state.user_name = result[0] 
                        st.session_state.user_email = result[1] 
                        st.rerun()
                    else:
                        st.error("❌ Invalid Email or Password.")
    st.stop()

# ==========================
# 🧭 TOP NAVIGATION BAR
# ==========================
st.markdown(f"<div style='text-align: right; margin-bottom: 10px;'><b>👤 {st.session_state.user_name}</b> | {st.session_state.user_email}</div>", unsafe_allow_html=True)

nav_cols = st.columns(6)
pages = ["🏠 Home", "📝 Resume Builder", "💡 Career Guide", "📊 ATS Analyzer", "🤖 AI Tools", "⚙️ Settings"]

for i, p in enumerate(pages):
    if nav_cols[i].button(p, use_container_width=True):
        st.session_state.page = p
        st.rerun()
st.divider()

# ==========================
# 🏠 HOME PAGE
# ==========================
if st.session_state.page == "🏠 Home":
    st.markdown(f"<h1 style='font-size: 35px; color: #3b82f6 !important;'>🚀 Welcome Back, {st.session_state.user_name}!</h1>", unsafe_allow_html=True)
    
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="dash-card-btn">', unsafe_allow_html=True)
        if st.button("📝\nResume Builder", use_container_width=True): st.session_state.page = "📝 Resume Builder"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="dash-card-btn">', unsafe_allow_html=True)
        if st.button("📊\nATS Analyzer", use_container_width=True): st.session_state.page = "📊 ATS Analyzer"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="dash-card-btn">', unsafe_allow_html=True)
        if st.button("🤖\nAI Tools & Suggestions", use_container_width=True): st.session_state.page = "🤖 AI Tools"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    c4, c5, c6 = st.columns(3)
    with c4:
        st.markdown('<div class="dash-card-btn">', unsafe_allow_html=True)
        if st.button("💡\nCareer Guide", use_container_width=True): st.session_state.page = "💡 Career Guide"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with c5:
        st.markdown('<div class="dash-card-btn">', unsafe_allow_html=True)
        if st.button("⚙️\nSettings", use_container_width=True): st.session_state.page = "⚙️ Settings"; st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
    with c6:
        st.markdown('<div class="dash-card-btn">', unsafe_allow_html=True)
        if st.button("🚪\nLogout", use_container_width=True): st.session_state.clear(); st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

# ==========================
# 📝 RESUME BUILDER
# ==========================
elif st.session_state.page == "📝 Resume Builder":
    st.title("📝 AI-Powered Resume Builder")
    template = st.selectbox("Choose Resume Template", ["Professional", "Modern", "Minimal"])

    st.subheader("👤 Personal Details")
    col1, col2, col3 = st.columns(3)
    with col1: name = st.text_input("Full Name", value=st.session_state.user_name)
    with col2: email = st.text_input("Email", value=st.session_state.user_email)
    with col3: phone = st.text_input("Phone Number", value=st.session_state.profile_details.get("phone", ""))
    
    col4, col5 = st.columns(2)
    with col4: address = st.text_input("Address", value=st.session_state.profile_details.get("address", ""))
    with col5:
        linkedin = st.text_input("LinkedIn URL", value=st.session_state.profile_details.get("linkedin", ""))
        github = st.text_input("GitHub URL", value=st.session_state.profile_details.get("github", ""))

    st.divider()

    st.subheader("🎓 Education & Skills")
    col_ed1, col_ed2 = st.columns(2)
    with col_ed1:
        degree = st.text_input("Degree & Role", value="B.Tech Computer Science")
        college = st.text_input("College Name", value="RNB Global University")
    with col_ed2:
        graduation = st.text_input("Graduation Year", value="2026")
        cgpa = st.text_input("CGPA")

    skills = st.text_area("🛠️ Skills (comma separated)", value="Python, Machine Learning, SQL")

    st.divider()

    st.subheader("📝 Professional Summary")
    summary_col1, summary_col2 = st.columns([4, 1])
    
    with summary_col2:
        st.write("") 
        if st.button("✨ Auto-Write", key="btn_sum"):
            if degree and skills:
                with st.spinner("Groq is writing fast..."):
                    prompt = f"Write a highly professional ATS-friendly resume summary for a {degree} student with skills: {skills}. Keep it under 50 words, use action verbs, and no first-person pronouns. Output ONLY the summary text."
                    st.session_state.auto_summary = call_groq_ai(prompt)
                    st.rerun() 
            else:
                st.warning("Please fill Degree and Skills first!")

    with summary_col1:
        summary = st.text_area("Summary", value=st.session_state.auto_summary, height=100)

    st.divider()

    st.subheader("🚀 Projects")
    proj_col1, proj_col2 = st.columns([2, 2])
    with proj_col1: basic_proj_name = st.text_input("Basic Project Name (e.g., AI Resume Builder)")
    with proj_col2: basic_proj_skills = st.text_input("Tech Used (e.g., Python, Streamlit)")

    st.caption("⚠️ Hit 'Enter' after typing in the text boxes before clicking the button!")
    if st.button("✨ Expand Project with AI", key="btn_proj"):
        if basic_proj_name and basic_proj_skills:
            with st.spinner("Groq is engineering bullet points..."):
                prompt = f"Write 2 impactful ATS-friendly bullet points for a project named '{basic_proj_name}' using '{basic_proj_skills}'. Use strong action verbs. Return ONLY the bullet points."
                new_bullets = call_groq_ai(prompt)
                st.session_state.auto_project += f"**{basic_proj_name}**\n{new_bullets}\n\n"
                st.rerun()
        else:
            st.warning("Please enter project name and tech used!")

    projects = st.text_area("Detailed Projects", value=st.session_state.auto_project, height=150)

    st.divider()

    st.subheader("💼 Experience & Certifications")
    col_exp1, col_exp2 = st.columns(2)
    with col_exp1: experience = st.text_area("Experience (Leave blank if fresher)")
    with col_exp2: certifications = st.text_area("Certifications")
        
    languages = st.text_input("🌐 Languages Known", value="English, Hindi")

    st.divider()

    if st.button("📄 Generate Final PDF", type="primary", use_container_width=True):
        st.session_state.profile_details["phone"] = phone
        st.session_state.profile_details["address"] = address
        st.session_state.profile_details["linkedin"] = linkedin
        st.session_state.profile_details["github"] = github
        
        try:
            with st.spinner("Generating PDF..."):
                pdf_path = generate_resume(template, name, email, phone, address, linkedin, github, summary, college, degree, cgpa, graduation, skills, projects, experience, certifications, languages)
            
            if pdf_path and os.path.exists(pdf_path):
                st.success("✅ Resume Generated Successfully!")
                generated_file_name = f"{template}_Resume_{st.session_state.user_name.replace(' ', '_')}.pdf"
                st.session_state.resume_history.append(generated_file_name)
                
                st.subheader("📄 Live Resume Preview")
                with st.expander("Click to Preview Resume", expanded=True):
                    show_pdf(pdf_path)

                with open(pdf_path, "rb") as file:
                    st.download_button("📥 Download Resume PDF", data=file, file_name=generated_file_name, mime="application/pdf")
            else:
                st.error("❌ PDF Generation Failed.")
        except Exception as e:
            st.error(f"❌ Error while generating PDF: {e}")

# ==========================
# 💡 CAREER GUIDE & 📊 ATS ANALYZER
# ==========================
elif st.session_state.page == "💡 Career Guide":
    st.title("💡 Career & Role Recommendations")
    role = st.selectbox("Select Target Role", ["Software Engineer", "Data Analyst", "Data Scientist", "Frontend Developer", "Backend Developer", "DevOps Engineer", "AI Engineer", "Cyber Security"])

    if st.button("Get Recommendations"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("<div class='white-card'><h4>🛠 Skills</h4></div>", unsafe_allow_html=True)
            for skill in recommend_skills(role): st.write(f"✅ {skill}")
        with col2:
            st.markdown("<div class='white-card'><h4>🚀 Projects</h4></div>", unsafe_allow_html=True)
            for project in recommend_projects(role): st.write(f"📌 {project}")
        with col3:
            st.markdown("<div class='white-card'><h4>📜 Certifications</h4></div>", unsafe_allow_html=True)
            for cert in recommend_certifications(role): st.write(f"🏆 {cert}")

elif st.session_state.page == "📊 ATS Analyzer":
    st.title("📊 ATS Resume Analyzer")
    uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])

    if uploaded_file is not None:
        text = extract_text(uploaded_file)
        score, result = calculate_ats_score(text)
        scan_key = f"{uploaded_file.name} (Scan {len(st.session_state.ats_scores)+1})"
        st.session_state.ats_scores[scan_key] = score

        st.subheader("📊 Basic ATS Score")
        st.progress(min(score, 100) / 100.0)
        st.success(f"Basic ATS Score : {score}/100")

        st.subheader("🎯 Resume vs Job Description")
        job_description = st.text_area("Paste Job Description Here", height=150)

        if st.button("Analyze JD Match"):
            if job_description.strip() != "":
                match_score, missing_keywords = match_resume_with_jd(text, job_description)
                st.subheader("🎯 JD Match Score")
                st.progress(min(match_score, 100) / 100.0)
                st.success(f"JD Match Score : {match_score}%")

# ==========================
# 🤖 AI TOOLS (SUGGESTIONS + IMPROVER)
# ==========================
elif st.session_state.page == "🤖 AI Tools":
    st.title("🤖 AI Resume Tools (Groq Powered)")
    st.markdown("Upload your existing resume to get actionable feedback or rewrite sections automatically.")
    
    tab_feedback, tab_improver = st.tabs(["📊 Get Resume Feedback", "✨ AI Auto-Improver"])
    
    with tab_feedback:
        st.subheader("Identify weak spots in your current resume")
        up_file_1 = st.file_uploader("Upload PDF for Feedback", type=["pdf"], key="file1")

        if up_file_1 is not None:
            resume_text_1 = extract_text(up_file_1)
            if st.button("Generate AI Feedback", type="primary"):
                with st.spinner("🤖 Groq is analyzing your resume..."):
                    prompt = f"Analyze this resume text and provide 3 actionable, highly professional suggestions to improve it for ATS systems and recruiters. Keep it brief and use bullet points.\nResume Text: {resume_text_1[:2000]}"
                    suggestions = call_groq_ai(prompt)
                st.markdown(f"<div class='white-card'>{suggestions}</div>", unsafe_allow_html=True)
                
    with tab_improver:
        st.subheader("Automatically rewrite and enhance sections")
        up_file_2 = st.file_uploader("Upload PDF to Enhance", type=["pdf"], key="file2")

        if up_file_2 is not None:
            resume_text_2 = extract_text(up_file_2)
            
            if st.button("✨ Auto-Improve Resume Sections", type="primary"):
                with st.spinner("🤖 Groq is writing high-impact improvements..."):
                    sum_prompt = f"Rewrite the professional summary from this resume text to make it ATS-friendly and highly impactful (Max 3 lines). Return ONLY the new summary text. Resume Text: {resume_text_2[:2000]}"
                    proj_prompt = f"Extract the projects from this resume and rewrite their bullet points using strong action verbs and metrics. Return ONLY the bullet points. Resume Text: {resume_text_2[:2000]}"
                    skill_prompt = f"Based on this resume, suggest 5-8 missing industry-relevant skills that the candidate should learn or add. Return ONLY the list. Resume Text: {resume_text_2[:2000]}"
                    
                    st.session_state.ai_improver_results = {
                        "summary": call_groq_ai(sum_prompt),
                        "projects": call_groq_ai(proj_prompt),
                        "skills": call_groq_ai(skill_prompt)
                    }

            if st.session_state.ai_improver_results:
                st.divider()
                st.markdown("### 🎯 Your Groq-Enhanced Content")
                
                with st.expander("📝 Rewritten Summary", expanded=True):
                    st.info("Copy this impactful summary to your resume builder:")
                    st.write(st.session_state.ai_improver_results["summary"])
                    
                with st.expander("🚀 Improved Projects", expanded=True):
                    st.info("Update your project section with these powerful bullet points:")
                    st.write(st.session_state.ai_improver_results["projects"])
                    
                with st.expander("🛠 Suggested Skills", expanded=True):
                    st.info("Consider adding or learning these skills to stand out:")
                    st.write(st.session_state.ai_improver_results["skills"])

# ==========================
# ⚙️ SETTINGS PAGE
# ==========================
elif st.session_state.page == "⚙️ Settings":
    st.title("⚙️ Account Settings")
    with st.form("profile_settings_form"):
        new_phone = st.text_input("Phone Number", value=st.session_state.profile_details["phone"])
        new_address = st.text_area("Address", value=st.session_state.profile_details["address"])
        new_linkedin = st.text_input("LinkedIn Profile URL", value=st.session_state.profile_details["linkedin"])
        new_github = st.text_input("GitHub Profile URL", value=st.session_state.profile_details["github"])
        if st.form_submit_button("Save Profile"):
            st.session_state.profile_details["phone"] = new_phone
            st.session_state.profile_details["address"] = new_address
            st.session_state.profile_details["linkedin"] = new_linkedin
            st.session_state.profile_details["github"] = new_github
            st.success("✅ Profile details updated successfully!")
            st.rerun()

# Global Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #94a3b8;'>© 2026 AI Resume Builder</p>", unsafe_allow_html=True)