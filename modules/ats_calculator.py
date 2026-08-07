import re

def calculate_ats_score(result, resume_text):

    # -------- Skill Score (70%) --------
    total_skills = len(result["jd_skills"])
    matched_skills = len(result["matched_skills"])

    if total_skills == 0:
        skill_score = 0
    else:
        skill_score = (matched_skills / total_skills) * 70

    # -------- Resume Sections (20%) --------
    sections = [
        "education",
        "experience",
        "skills",
        "projects"
    ]

    found_sections = 0

    resume_lower = resume_text.lower()

    for section in sections:
        if section in resume_lower:
            found_sections += 1

    section_score = (found_sections / len(sections)) * 20

    # -------- Contact Information (10%) --------
    email = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", resume_text)
    phone = re.search(r"\b\d{10}\b", resume_text)

    contact_score = 10 if email and phone else 0

    ats_score = round(skill_score + section_score + contact_score)

    return {
        "ats_score": ats_score
    }