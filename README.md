# 📄 AI Resume Builder

An AI-powered Resume Builder developed using **Python** and **Streamlit** that helps users create professional resumes, improve resume content with AI, analyze ATS compatibility, and generate downloadable PDF resumes.

---

## 🚀 Features

- 🔐 User Registration & Login
- 📝 Resume Builder
- 🤖 AI Resume Improver (Groq AI)
- 📊 ATS Resume Analyzer
- 📄 PDF Resume Generation
- 🎨 Multiple Themes
  - Light Mode
  - Dark Mode
  - Reading Mode
- 👤 User Profile Management
- 📥 Resume Preview & Download

---

## 🛠️ Tech Stack

- Python
- Streamlit
- SQLite
- Groq API
- dotenv
- Pandas
- Base64
- PDF Generation

---

## 📂 Project Structure

```
AI-Resume-Builder/
│
├── app.py
├── users.db
├── .env
├── requirements.txt
├── README.md
│
├── modules/
│   ├── pdf_generator.py
│   ├── resume_analyzer.py
│   ├── ats_score.py
│   ├── jd_matcher.py
│   ├── json_storage.py
│   ├── resume_preview.py
│   └── skill_recommender.py
│
└── assets/
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Resume-Builder.git
```

```bash
cd AI-Resume-Builder
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📋 Modules Used

- Authentication System
- Resume Builder
- Resume PDF Generator
- Resume Preview
- Resume Analyzer
- ATS Score Calculator
- Job Description Matcher
- JSON Storage
- AI Skill Recommendation

---

## 📸 Application Workflow

1. Register/Login
2. Build Resume
3. Generate AI Summary
4. Improve Resume using AI
5. Analyze ATS Score
6. Generate PDF
7. Preview & Download Resume

---

## 📌 Future Improvements

- Multiple Resume Templates
- Resume History
- Cover Letter Generator
- AI Interview Preparation
- Resume Sharing
- Cloud Database Support
- Export to DOCX
- Multi-language Resume Support

---

## 👨‍💻 Author

**Vishwajeet Jha**

B.Tech Computer Science Engineering

---

## 📄 License

This project is developed for educational and learning purposes.
