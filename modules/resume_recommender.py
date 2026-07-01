# modules/resume_recommender.py

def recommend_resume_content(skills, target_role):
    """
    Recommend resume summary, projects, and keywords
    based on target role and skills.
    """

    role_data = {
        "Software Engineer": {
            "summary": """
Passionate Software Engineer with strong knowledge of Python,
Data Structures, Algorithms, SQL, and Web Development.
Experienced in building scalable applications and solving real-world problems.
""",
            "keywords": [
                "Python",
                "Data Structures",
                "Algorithms",
                "OOP",
                "SQL",
                "Git",
                "Problem Solving"
            ],
            "projects": [
                "AI Resume Builder",
                "Student Management System",
                "E-Commerce Website"
            ]
        },

        "Data Scientist": {
            "summary": """
Data Science enthusiast skilled in Machine Learning,
Data Analysis, Python, Pandas, NumPy, and Visualization.
Passionate about extracting insights from data.
""",
            "keywords": [
                "Machine Learning",
                "Pandas",
                "NumPy",
                "Matplotlib",
                "Scikit-Learn",
                "Data Cleaning"
            ],
            "projects": [
                "Customer Churn Prediction",
                "House Price Prediction",
                "Sales Forecasting"
            ]
        },

        "AI Engineer": {
            "summary": """
AI Engineer with knowledge of Generative AI,
Machine Learning, Deep Learning, NLP, and LLMs.
Focused on building intelligent applications.
""",
            "keywords": [
                "Python",
                "TensorFlow",
                "PyTorch",
                "LLM",
                "NLP",
                "Deep Learning"
            ],
            "projects": [
                "AI Resume Analyzer",
                "Chatbot Assistant",
                "Image Classification System"
            ]
        },

        "Cyber Security": {
            "summary": """
Cyber Security enthusiast with knowledge of
Ethical Hacking, Network Security, Vulnerability Assessment,
and Penetration Testing.
""",
            "keywords": [
                "Kali Linux",
                "Network Security",
                "Penetration Testing",
                "OWASP",
                "Ethical Hacking"
            ],
            "projects": [
                "Network Vulnerability Scanner",
                "Password Strength Checker",
                "Security Audit Tool"
            ]
        }
    }

    data = role_data.get(
        target_role,
        {
            "summary": "Professional with technical and problem-solving skills.",
            "keywords": skills,
            "projects": []
        }
    )

    return {
        "summary": data["summary"],
        "keywords": data["keywords"],
        "projects": data["projects"]
    }