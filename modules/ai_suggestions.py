import os
import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

def get_ai_suggestions(resume_text):
    if not api_key:
        return "⚠️ Error: GEMINI_API_KEY is missing in your .env file."
    
    # 🛑 FIX: URL updated to gemini-pro strictly
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"
    headers = {'Content-Type': 'application/json'}
    prompt = f"Analyze this resume text and provide 3 actionable, highly professional suggestions to improve it for ATS systems and recruiters. Keep it brief and use bullet points.\nResume Text: {resume_text[:2000]}"
    data = {"contents": [{"parts": [{"text": prompt}]}]}
    
    try:
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            return result['candidates'][0]['content']['parts'][0]['text']
        else:
            return f"API Error {response.status_code}: Model issue. Details: {response.text}"
    except Exception as e:
        return f"System Error: {str(e)}"