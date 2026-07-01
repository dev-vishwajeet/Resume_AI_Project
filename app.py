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
    initial_sidebar_state="expanded" # Sidebar open for themes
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

def call_groq_ai(prompt):
    groq_api_key = os.getenv("GROQ_API_KEY")
    if not groq_api_key: return "⚠️ Error: GROQ_API_KEY is missing in your .env file."
    try:
        client = Groq(api_key=groq_api_key)
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant", 
            temperature=0.7,
        )
        return chat_completion.choices[0].message.content
    except Exception as e: 
        return f"System Error: {str(e)}"

# ==========================
# Database Functions
# ==========================
def make_hashes(password): return hashlib.sha256(str.encode(password)).hexdigest()

def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT PRIMARY KEY, password TEXT)''')
    conn.commit(); conn.close()

init_db()

def get_base64(file_path):
    if not os.path.exists(file_path): return None
    with open(file_path, "rb") as f: return base64.b64encode(f.read()).decode()

# ==========================
# Session State
# ==========================
if "logged_in" not in st.session_state: st.session_state.logged_in = False
if "user_name" not in st.session_state: st.session_state.user_name = ""
if "user_email" not in st.session_state: st.session_state.user_email = ""
if "page" not in st.session_state: st.session_state.page = "🏠 Home"
if "profile_details" not in st.session_state: st.session_state.profile_details = {"phone": "", "address": "", "linkedin": "", "github": ""}
if "auto_summary" not in st.session_state: st.session_state.auto_summary = ""
if "auto_project" not in st.session_state: st.session_state.auto_project = ""
if "auto_skills" not in st.session_state: st.session_state.auto_skills = ""
if "ai_improver_results" not in st.session_state: st.session_state.ai_improver_results = None
if "app_theme" not in st.session_state: st.session_state.app_theme = "🌞 Light Mode"

# ==========================
# 🎨 DYNAMIC THEME ENGINE
# ==========================
with st.sidebar:
    st.markdown("### 🎨 Appearance")
    selected_theme = st.radio("Select Mode:", ["🌞 Light Mode", "🌙 Dark Mode", "📖 Reading Mode"])
    if selected_theme != st.session_state.app_theme:
        st.session_state.app_theme = selected_theme
        st.rerun()

# Theme Logic
if st.session_state.app_theme == "🌙 Dark Mode":
    bg_color, text_color, card_bg, border_color = "#0f172a", "#f8fafc", "#1e293b", "#334155"
elif st.session_state.app_theme == "📖 Reading Mode":
    bg_color, text_color, card_bg, border_color = "#F4ECD8", "#433422", "#FFF9E6", "#D3C6AA"
else: # Light Mode
    bg_color, text_color, card_bg, border_color = "#f8fafc", "#0f172a", "#ffffff", "#cbd5e1"

st.markdown(f"""
    <style>
    [data-testid="stAppViewContainer"], .stApp {{
        background: {bg_color} !important;
        color: {text_color} !important;
    }}
    h1, h2, h3, h4, h5, p, label, span, div {{ color: {text_color} !important; }}
    [data-testid="stForm"], .white-card {{
        background: {card_bg} !important;
        border-radius: 15px !important;
        border: 1px solid {border_color} !important;
        padding: 2rem !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05) !important;
    }}
    .stTextInput input, .stTextArea textarea, .stSelectbox div {{
        background-color: {card_bg} !important;
        color: {text_color} !important;
        border: 1px solid {border_color} !important;
    }}
    .stButton>button {{
        background: linear-gradient(90deg, #3b82f6, #2563eb) !important;
        color: white !important;
        border-radius: 8px !important;
        border: none !important;
    }}
    .dash-card-btn > button {{
        background: {card_bg} !important;
        color: {text_color} !important;
        border: 2px solid {border_color} !important;
    }}
    </style>
""", unsafe_allow_html=True)

# ==========================
# 🔐 LOGIN PAGE
# ==========================
if not st.session_state.logged_in:
    st.markdown("<h1 style='text-align: center; font-size: 3.5rem;'>📄 AI Resume Builder</h1>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        auth_mode = st.radio("", ["Login", "Register"], horizontal=True, label_visibility="collapsed")
        if auth_mode == "Register":
            with st.form("register_form"):
                new_name = st.text_input("Full Name")
                new_email = st.text_input("Email")
                new_password = st.text_input("Password", type="password")
                if st.form_submit_button("Register"):
                    conn = sqlite3.connect('users.db'); c = conn.cursor()
                    c.execute("INSERT INTO users (name, email, password) VALUES (?,?,?)", (new_name, new_email, make_hashes(new_password)))
                    conn.commit(); conn.close()
                    st.success("✅ Account Created! Switch to Login.")
        else:
            with st.form("login_form"):
                email = st.text_input("Email")
                password = st.text_input("Password", type="password")
                if st.form_submit_button("🚀 Login"):
                    conn = sqlite3.connect('users.db'); c = conn.cursor()
                    c.execute("SELECT name, email FROM users WHERE email=? AND password=?", (email, make_hashes(password)))
                    result = c.fetchone()
                    conn.close()
                    if result:
                        st.session_state.logged_in, st.session_state.user_name, st.session_state.user_email = True, result[0], result[1]
                        st.rerun()
                    else: st.error("❌ Invalid Credentials")
    st.stop()

# ==========================
# 🧭 NAVIGATION
# ==========================
st.markdown(f"<div style='text-align: right;'><b>👤 {st.session_state.user_name}</b></div>", unsafe_allow_html=True)
pages = ["🏠 Home", "📝 Resume Builder", "🤖 AI Tools", "📊 ATS Analyzer"]
nav_cols = st.columns(len(pages))
for i, p in enumerate(pages):
    if nav_cols[i].button(p, use_container_width=True):
        st.session_state.page = p
        st.rerun()
st.divider()

# ==========================
# 🏠 HOME PAGE
# ==========================
if st.session_state.page == "🏠 Home":
    st.markdown(f"<h1>🚀 Welcome, {st.session_state.user_name}!</h1>", unsafe_allow_html=True)
    st.info("👈 Use the left sidebar to change App Themes (Dark/Reading Mode)!")

# ==========================
# 📝 RESUME BUILDER
# ==========================
elif st.session_state.page == "📝 Resume Builder":
    st.title("📝 AI-Powered Resume Builder")
    template = st.selectbox("Template", ["Professional", "Modern"])

    st.subheader("👤 Details")
    col1, col2 = st.columns(2)
    with col1: 
        name = st.text_input("Name", value=st.session_state.user_name)
        phone = st.text_input("Phone")
    with col2: 
        email = st.text_input("Email", value=st.session_state.user_email)
        linkedin = st.text_input("LinkedIn")
    
    st.subheader("🎓 Education & 🛠️ Skills")
    degree = st.text_input("Degree", value="B.Tech Computer Science")
    skills = st.text_area("Skills", value=st.session_state.auto_skills) # Linked to AI

    st.subheader("📝 Summary")
    if st.button("✨ Auto-Write Summary"):
        st.session_state.auto_summary = call_groq_ai(f"Write a 40-word ATS summary for {degree} with skills: {skills}")
        st.rerun()
    summary = st.text_area("Summary Text", value=st.session_state.auto_summary, height=100)

    st.subheader("🚀 Projects")
    projects = st.text_area("Projects (Markdown/Bullets)", value=st.session_state.auto_project, height=150)

    st.divider()
    if st.button("📄 Generate & Preview PDF", type="primary"):
        # Dummy PDF Gen Call (Make sure your generate_resume function works here)
        pdf_path = generate_resume(template, name, email, phone, "", linkedin, "", summary, "College", degree, "", "2026", skills, projects, "", "", "English")
        if pdf_path and os.path.exists(pdf_path):
            st.success("✅ PDF Ready!")
            show_pdf(pdf_path)
            with open(pdf_path, "rb") as f:
                st.download_button("📥 Download PDF", f, "Resume.pdf")

# ==========================
# 🤖 AI TOOLS (Auto-Improver)
# ==========================
elif st.session_state.page == "🤖 AI Tools":
    st.title("🤖 AI Resume Improver")
    st.markdown("Upload your current resume. Groq AI will enhance it, and you can instantly apply it to your Builder!")
    
    up_file = st.file_uploader("Upload PDF", type=["pdf"])
    if up_file:
        resume_text = extract_text(up_file)
        if st.button("✨ Enhance My Resume with AI"):
            with st.spinner("Writing enhancements..."):
                st.session_state.ai_improver_results = {
                    "summary": call_groq_ai(f"Rewrite this summary to be ATS-friendly and impactful (3 lines): {resume_text[:1000]}"),
                    "projects": call_groq_ai(f"Extract and rewrite projects with strong action verbs: {resume_text[:2000]}"),
                    "skills": call_groq_ai(f"Extract skills and suggest 3 more relevant ones (Comma separated): {resume_text[:1000]}")
                }
        
        if st.session_state.ai_improver_results:
            st.success("✅ Enhancements Ready!")
            with st.expander("📝 See Enhanced Summary", expanded=True): st.write(st.session_state.ai_improver_results["summary"])
            with st.expander("🚀 See Enhanced Projects"): st.write(st.session_state.ai_improver_results["projects"])
            
            # 🔥 THE MAGIC BUTTON 🔥
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("✅ Apply Changes & Go to Preview/Download", type="primary", use_container_width=True):
                # Transfer AI data to Builder
                st.session_state.auto_summary = st.session_state.ai_improver_results["summary"]
                st.session_state.auto_project = st.session_state.ai_improver_results["projects"]
                st.session_state.auto_skills = st.session_state.ai_improver_results["skills"]
                
                # Automatically change page to Resume Builder
                st.session_state.page = "📝 Resume Builder"
                st.rerun()

# ==========================
# 📊 ATS ANALYZER (Kept as it is)
# ==========================
elif st.session_state.page == "📊 ATS Analyzer":
    st.title("📊 ATS Resume Analyzer")
    st.info("Upload your generated PDF here to check ATS score!")