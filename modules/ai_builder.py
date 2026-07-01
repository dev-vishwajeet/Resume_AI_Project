import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# 🛑 YAHAN FIXED LINK HAI: gemini-pro (Isse Auto-Write chalega)
def call_gemini_api(prompt):
    if not api_key: return "⚠️ Error: GEMINI_API_KEY is missing in your .env file."
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"
    headers = {'Content-Type': 'application/json'}
    data = {"contents": [{"parts": [{"text": prompt}]}]}
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200: return response.json()['candidates'][0]['content']['parts'][0]['text']
        else: return f"API Error: {response.status_code} - {response.text}"
    except Exception as e: return f"System Error: {str(e)}"

def generate_professional_summary(degree, skills):
    prompt = f"Write a highly professional ATS-friendly resume summary for a {degree} student with skills: {skills}. Keep it under 50 words, use action verbs, and no first-person pronouns."
    return call_gemini_api(prompt)

def expand_project_description(name, tech):
    prompt = f"Write 2 impactful ATS-friendly bullet points for a project named '{name}' using '{tech}'. Use strong action verbs."
    return call_gemini_api(prompt)