# modules/skill_matcher.py
import re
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
SKILL_CATEGORIES = {
    "Programming": [
        "Python",
        "Java",
        "C++"
    ],

    "Web": [
        "HTML",
        "CSS",
        "Flask",
        "React",
        "JavaScript",
        "Node.js"
    ],

    "Database": [
        "SQL",
        "MySQL",
        "MongoDB"
    ],

    "Tools": [
        "Git",
        "Docker"
    ]
}
SKILL_ALIASES = {
    "Python": [
        "python",
        "python programming",
        "python developer",
        "python development"
    ],

    "JavaScript": [
        "javascript",
        "js",
        "javascript development"
    ],

    "Node.js": [
        "node.js",
        "nodejs",
        "node js"
    ]
}
def normalize_text(text):
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s]", "", text)
    return text.strip()
def extract_skills_from_text(jd_skills):
    found_skills = []
    text = normalize_text(jd_skills)
    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            if normalize_text(alias) in text:
                found_skills.append(skill)
                break
    return found_skills
def categorize_skills(found_skills):
    categorized = {}
    for category, skills in SKILL_CATEGORIES.items():
        matched = []
        for skill in skills:
            if skill in found_skills:
                matched.append(skill)
        categorized[category] = matched
    return categorized
def match_skills(resume_text, job_description):
    # 1. Text se skills extract karo
    resume_skills = extract_skills_from_text(resume_text)
    jd_skills = extract_skills_from_text(job_description)
    # 2. Categories extract karo (Naya Add Hua Hai)
    resume_categories = categorize_skills(resume_skills)
    jd_categories = categorize_skills(jd_skills)
    # 3. Matching logic (aapka existing logic)
    resume_set = set([normalize_text(s) for s in resume_skills])
    matched = []
    missing = []
    for skill in jd_skills:
        if normalize_text(skill) in resume_set:
            matched.append(skill)
        else:
            missing.append(skill)
    # 4. Final Return Statement (Updated Dictionary)
    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "resume_categories": resume_categories,
        "jd_categories": jd_categories,
    }
#print(normalize_text("python developer!"))
#print(extract_skills_from_text("I need PYTHON, Flask and SQL!!!"))
#print(extract_skills_from_text("We need a Python Developer"))
#print(extract_skills_from_text("Looking for Python Programming and JavaScript Development"))
