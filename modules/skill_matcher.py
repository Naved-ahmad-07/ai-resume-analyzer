# modules/skill_matcher.py

# Task 3: Predefined skills list
PREDEFINED_SKILLS = [
    "Python", "Java", "C++", "Flask", "SQL", 
    "Git", "Docker", "React", "JavaScript", "REST API"
]

def extract_skills_from_text(text):
    """Text (JD) me se predefined skills search karke list banata hai."""
    found_skills = []
    text_lower = text.lower()
    
    for skill in PREDEFINED_SKILLS:
        if skill.lower() in text_lower:
            found_skills.append(skill)
            
    return found_skills

def match_skills(resume_skills, jd_skills):
    """Task 4 & 5: Resume aur JD skills compare karke dictionary return karta hai."""
    resume_set = set(resume_skills)
    jd_set = set(jd_skills)
    
    matched_skills = list(resume_set.intersection(jd_set))
    missing_skills = list(jd_set.difference(resume_set))
    
    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }