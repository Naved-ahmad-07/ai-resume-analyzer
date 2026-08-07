def generate_suggestions(result, resume_text):

    suggestions = []

    ats = result["ats_score"]

    if ats >= 90:
        suggestions.append("Excellent resume. Only minor improvements needed.")

    elif ats >= 70:
        suggestions.append("Good resume. Add missing skills to improve your ATS score.")

    else:
        suggestions.append("Resume needs significant improvement.")

    for skill in result["missing_skills"]:
        suggestions.append(f"Add {skill}")

    resume = resume_text.lower()

    if "projects" not in resume:
        suggestions.append("Improve Projects Section")

    if "certification" not in resume:
        suggestions.append("Add Certifications")

    return suggestions