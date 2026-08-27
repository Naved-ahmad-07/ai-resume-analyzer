import re
#skill match percentage calculate krne ke liye
def calculate_skill_match(result):
    total_skills = len(result["jd_skills"])
    matched_skills = len(result["matched_skills"])
    if total_skills == 0:
        return 0
    return (matched_skills / total_skills) * 100
#resume sections score check krne ke liye
def calculate_section_score(resume_text):
    sections = [
        "education",
        "experience",
        "skills",
        "projects",
        "certifications"
    ]
    resume_lower = resume_text.lower()
    found_sections = 0
    for section in sections:
        if section in resume_lower:
            found_sections += 1
    return (found_sections / len(sections)) * 100
#contact information check krne ke liye
def calculate_contact_score(resume_text):
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    phone_pattern = r"\b\d{10}\b"
    email = re.search(email_pattern, resume_text)
    phone = re.search(phone_pattern, resume_text)
    if email and phone:
        return 100
    elif email or phone:
        return 50
    return 0
#main function:in 3no ko milake final ats score nikalega
def calculate_ats_score(skill_match_percentage, section_percentage, contact_percentage):
    skill_score = skill_match_percentage * 0.70
    section_score = section_percentage * 0.20
    contact_score = contact_percentage * 0.10
    final_score = skill_score + section_score + contact_score
    return {
        "skill_match": round(skill_match_percentage, 2),
        "section_score": round(section_percentage, 2),
        "contact_score": round(contact_percentage, 2),
        "ats_score": round(final_score, 2)
    }
