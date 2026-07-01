import re

def match_resume_with_jd(resume_text, job_description):

    resume_text = resume_text.lower()
    job_description = job_description.lower()

    stop_words = {
        "the","and","or","with","for","to","of","in","on","at",
        "a","an","is","are","be","as","by","from","will","have",
        "has","should","must","our","your","you","we","their",
        "this","that","job","candidate","experience","required"
    }

    resume_words = set(re.findall(r"\b[a-zA-Z]+\b", resume_text))
    jd_words = set(re.findall(r"\b[a-zA-Z]+\b", job_description))

    resume_words = resume_words - stop_words
    jd_words = jd_words - stop_words

    matched_words = resume_words.intersection(jd_words)

    missing_keywords = sorted(list(jd_words - resume_words))

    if len(jd_words) == 0:
        match_score = 0
    else:
        match_score = int(
            (len(matched_words) / len(jd_words)) * 100
        )

    return match_score, missing_keywords