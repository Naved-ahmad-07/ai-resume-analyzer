# modules/skill_matcher.py

# Task 3: Predefined skills list
PREDEFINED_SKILLS =  [
    "Python",
    "Flask",
    "SQL",
    "Git",
    "Docker",
    "Java",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "React",
    "Node.js",
    "MongoDB",
    "MySQL",
    "AWS",
    "JAVA"
]


def extract_skills_from_text(jd_skills):
    """Text (JD) me se predefined skills search karke list banata hai."""
    found_skills = []
    text_lower = jd_skills.lower()
    
    for skill in PREDEFINED_SKILLS:
        if skill.lower() in text_lower:
            found_skills.append(skill)
            
    return found_skills

def match_skills(resume_text, jd_text):
    """Task 4 & 5: Resume aur JD skills compare karke dictionary return karta hai."""
    resume_skill = extract_skills_from_text(resume_text)
    jd_skills = extract_skills_from_text(jd_text)


    matched=[]
    missing=[]

    for skill in jd_skills:
        if skill in resume_skill:
            matched.append(skill)
        else:
            missing.append(skill)
    
    return {
        "resume_skills":resume_skill,
        "jd_skills":jd_skills,
        "matched_skills": matched,
        "missing_skills":missing
    }