def calculate_ats_score(text):

    score = 0

    result = {}

    text = text.lower()

    if "@" in text:
        score += 10
        result["Email"] = "✅ Found"
    else:
        result["Email"] = "❌ Missing"

    if "education" in text:
        score += 20
        result["Education"] = "✅ Found"
    else:
        result["Education"] = "❌ Missing"

    if "skills" in text:
        score += 20
        result["Skills"] = "✅ Found"
    else:
        result["Skills"] = "❌ Missing"

    if "project" in text:
        score += 20
        result["Projects"] = "✅ Found"
    else:
        result["Projects"] = "❌ Missing"

    if "experience" in text:
        score += 20
        result["Experience"] = "✅ Found"
    else:
        result["Experience"] = "❌ Missing"

    if "summary" in text:
        score += 10
        result["Summary"] = "✅ Found"
    else:
        result["Summary"] = "❌ Missing"

    return score, result