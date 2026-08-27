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
        "skill_match": skill_match_percentage,
        "section_score": section_percentage,
        "contact_score": contact_percentage,
        "ats_score": round(final_score)
    }


# TEST CODE 
if __name__ == "__main__":
    # 1. Sample Resume aur Job Description
    sample_resume = """
    John Doe
    Email: john@example.com | Phone: 9876543210
    
    Education: B.Tech in CSE
    Skills: Python, SQL, Git, HTML
    Experience: 2 years as Python Developer
    Projects: E-commerce Web App
    """

    sample_jd = """
    Looking for a Python Developer.
    Required Skills: Python, Django, SQL, Docker, HTML
    """

    # 2. Pehle skills match karwayenge
    # (Agar match_skills doosri file me hai to import karna hoga)
    mock_match_result = {
        "resume_skills": ["Python", "SQL", "Git", "HTML"],
        "jd_skills": ["Python", "Django", "SQL", "Docker", "HTML"],
        "matched_skills": ["Python", "SQL", "HTML"],
        "missing_skills": ["Django", "Docker"]
    }

    # 3. Teeno scores nikalo
    skill_pct = calculate_skill_match(mock_match_result)
    section_pct = calculate_section_score(sample_resume)
    contact_pct = calculate_contact_score(sample_resume)

    # 4. ATS Score calculate karo
    final_ats = calculate_ats_score(skill_pct, section_pct, contact_pct)

    # 5. Output Print karo
    print("\n--- ATS SCORE REPORT ---")
    print(f"Skill Match Score:   {skill_pct:.2f}%")
    print(f"Section Check Score: {section_pct:.2f}%")
    print(f"Contact Info Score:  {contact_pct:.2f}%")
    print("------------------------")
    print(f"FINAL ATS SCORE:     {final_ats['ats_score']} / 100")