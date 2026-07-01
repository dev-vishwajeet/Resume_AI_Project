# ==========================================
# Skill Recommender Module
# ==========================================

def recommend_skills(role):

    skills_data = {
        "Software Engineer": [
            "Python", "Java", "C++", "SQL",
            "Data Structures", "Algorithms",
            "Git", "OOP", "Problem Solving"
        ],

        "Data Analyst": [
            "Python", "SQL", "Excel",
            "Power BI", "Tableau",
            "Statistics", "Data Visualization"
        ],

        "Data Scientist": [
            "Python", "Machine Learning",
            "Deep Learning", "Pandas",
            "NumPy", "Scikit-Learn",
            "TensorFlow"
        ],

        "Frontend Developer": [
            "HTML", "CSS", "JavaScript",
            "React", "Bootstrap",
            "Tailwind CSS", "Responsive Design"
        ],

        "Backend Developer": [
            "Python", "Django",
            "Flask", "Node.js",
            "REST API", "SQL",
            "MongoDB"
        ],

        "DevOps Engineer": [
            "Docker", "Kubernetes",
            "AWS", "Linux",
            "CI/CD", "Jenkins",
            "Terraform"
        ],

        "AI Engineer": [
            "Python", "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "PyTorch",
            "LLM",
            "Generative AI"
        ],

        "Cyber Security": [
            "Network Security",
            "Ethical Hacking",
            "Penetration Testing",
            "Wireshark",
            "Linux",
            "Cryptography"
        ]
    }

    return skills_data.get(role, [])


# ==========================================
# Project Recommendations
# ==========================================

def recommend_projects(role):

    project_data = {

        "Software Engineer": [
            "Library Management System",
            "Online Examination System",
            "E-Commerce Website"
        ],

        "Data Analyst": [
            "Sales Dashboard",
            "Customer Analysis",
            "HR Analytics Project"
        ],

        "Data Scientist": [
            "House Price Prediction",
            "Spam Detection",
            "Customer Churn Prediction"
        ],

        "Frontend Developer": [
            "Portfolio Website",
            "Netflix Clone",
            "Weather App"
        ],

        "Backend Developer": [
            "REST API System",
            "Authentication Server",
            "Inventory Management Backend"
        ],

        "DevOps Engineer": [
            "CI/CD Pipeline Project",
            "Dockerized Application",
            "AWS Deployment Automation"
        ],

        "AI Engineer": [
            "AI Resume Builder",
            "Chatbot using Gemini",
            "Image Classification System"
        ],

        "Cyber Security": [
            "Vulnerability Scanner",
            "Network Monitoring Tool",
            "Password Strength Checker"
        ]
    }

    return project_data.get(role, [])


# ==========================================
# Certification Recommendations
# ==========================================

def recommend_certifications(role):

    cert_data = {

        "Software Engineer": [
            "Google IT Automation",
            "Meta Programming Certificate"
        ],

        "Data Analyst": [
            "Google Data Analytics",
            "Microsoft Power BI"
        ],

        "Data Scientist": [
            "IBM Data Science",
            "Machine Learning Specialization"
        ],

        "Frontend Developer": [
            "Meta Front-End Developer",
            "JavaScript Certification"
        ],

        "Backend Developer": [
            "Django Certification",
            "REST API Development"
        ],

        "DevOps Engineer": [
            "AWS Cloud Practitioner",
            "Docker Certification"
        ],

        "AI Engineer": [
            "Google AI Essentials",
            "Generative AI Certification"
        ],

        "Cyber Security": [
            "CEH",
            "CompTIA Security+"
        ]
    }

    return cert_data.get(role, [])


# ==========================================
# Resume Content Recommendation
# ==========================================

def recommend_resume_content(skills, role):

    summary = (
        f"Aspiring {role} with strong knowledge of "
        f"{', '.join(skills)}. Passionate about building "
        f"real-world solutions and continuously learning "
        f"new technologies."
    )

    keywords = recommend_skills(role)

    projects = recommend_projects(role)

    return {
        "summary": summary,
        "keywords": keywords,
        "projects": projects
    }