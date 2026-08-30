import re
#skill match percentage calculate krne ke liye
def calculate_skill_match(result):
    total_skills = len(result["jd_skills"])
    matched_skills = len(result["matched_skills"])
    if total_skills == 0:
        return 0
    return (matched_skills / total_skills) * 100
#resume sections score check krne ke liye
def calculate_section_score(resume_data):
    sections = [
        resume_data.get("name"),
        resume_data.get("email"),
        resume_data.get("phone"),
        resume_data.get("education"),
        resume_data.get("projects")
    ]

    filled_sections = sum(
        1 for section in sections
        if section
    )

    section_score = (
        filled_sections / len(sections)
    ) * 100
    return section_score

#contact information check krne ke liye
def calculate_contact_score(resume_data):
    contact_score = 0

    if resume_data.get("email"):
        contact_score += 50

    if resume_data.get("phone"):
        contact_score += 50
    return contact_score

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
