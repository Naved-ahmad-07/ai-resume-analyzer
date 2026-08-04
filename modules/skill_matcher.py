# modules/skill_matcher.py

# Task 3: Predefined skills list
PREDEFINED_SKILLS = [
    "Python", "Java", "C++", "Flask", "SQL", 
    "Git", "Docker", "React", "JavaScript", "REST API"
]

def extract_skills_from_text(jd_skills):
    """Text (JD) me se predefined skills search karke list banata hai."""
    found_skills = []
    text_lower = jd_skills.lower()
    
    for skill in PREDEFINED_SKILLS:
        if skill.lower() in text_lower:
            found_skills.append(skill)
            
    return found_skills

def match_skills(resume_skills, jd_skills):
    """Task 4 & 5: Resume aur JD skills compare karke dictionary return karta hai."""
    resume_set = {skill.lower() for skill in resume_skills}
    jd_set = {skill.lower() for skill in jd_skills}

    matched=[]
    missing=[]

    for skill in jd_skills:
        if skill.lower() in resume_set:
            matched.append(skill)
        else:
            missing.append(skill)
    
    return {
        "matched_skills": matched,
        "missing_skills":missing
    }