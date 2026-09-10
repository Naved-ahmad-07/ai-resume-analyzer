# modules/skill_matcher.py

import re


# ==========================================
# PREDEFINED SKILLS
# ==========================================

PREDEFINED_SKILLS = [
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
    "C#",
    "PHP",
    "Ruby",
    "Swift",
    "Kotlin",
    "TypeScript",
    "Angular",
    "Vue.js",
    "Django",
    "Spring",
    "Laravel",
    "Express.js",
    "GraphQL",
    "REST API",
    "Machine Learning",
    "Deep Learning",
    "Data Analysis",
    "Data Visualization",
    "Natural Language Processing",
    "Computer Vision",
    "DevOps",
    "CI/CD",
    "Agile Methodologies",
    "Scrum",
    "Kanban",
    "Project Management"
]


# ==========================================
# SKILL CATEGORIES
# ==========================================

SKILL_CATEGORIES = {

    "Programming": [
        "Python",
        "Java",
        "C++",
        "JavaScript",
        "C#",
        "PHP",
        "Ruby",
        "Swift",
        "Kotlin",
        "TypeScript"
    ],

    "Web": [
        "HTML",
        "CSS",
        "Flask",
        "React",
        "JavaScript",
        "Node.js",
        "Django",
        "Spring",
        "Laravel",
        "Express.js",
        "Angular",
        "Vue.js"
    ],

    "Database": [
        "SQL",
        "MySQL",
        "MongoDB"
    ],

    "Tools": [
        "Git",
        "Docker",
        "AWS",
        "DevOps",
        "CI/CD"
    ]
}


# ==========================================
# SKILL ALIASES
# ==========================================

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
    ],

    "REST API": [
        "rest api",
        "rest apis",
        "restful api",
        "restful apis"
    ],

    "C++": [
        "c++",
        "cpp"
    ],

    "C#": [
        "c#",
        "c sharp"
    ],

    "MySQL": [
        "mysql",
        "my sql"
    ],

    "MongoDB": [
        "mongodb",
        "mongo db"
    ]
}


# ==========================================
# NORMALIZATION
# ==========================================

def normalize_text(text):

    text = text.lower()

    # Extra spaces remove
    text = re.sub(r"\s+", " ", text)

    # Punctuation remove
    text = re.sub(r"[^\w\s]", "", text)

    return text.strip()


# ==========================================
# EXTRACT SKILLS
# ==========================================

def extract_skills_from_text(text):

    if not isinstance(text, str):
        return []

    normalized_text = normalize_text(text)

    found_skills = []

    for skill in PREDEFINED_SKILLS:

        # Check aliases first
        aliases = SKILL_ALIASES.get(
            skill,
            [skill]
        )

        for alias in aliases:

            normalized_alias = normalize_text(alias)

            # Word boundary matching
            pattern = r"\b" + re.escape(normalized_alias) + r"\b"

            if re.search(pattern, normalized_text):

                if skill not in found_skills:
                    found_skills.append(skill)

                break

    return found_skills


# ==========================================
# CATEGORIZE SKILLS
# ==========================================

def categorize_skills(found_skills):

    categorized = {}

    for category, skills in SKILL_CATEGORIES.items():

        matched = []

        for skill in skills:

            if skill in found_skills:

                matched.append(skill)

        categorized[category] = matched

    return categorized


# ==========================================
# MATCH RESUME WITH JD
# ==========================================

def match_skills(resume_data, job_description):

    # Resume skills
    resume_skills = extract_skills_from_text(resume_data.get("text", ""))
    resume_skills = list(dict.fromkeys(resume_skills))  # Remove duplicates

    # JD skills
    jd_skills = extract_skills_from_text(job_description)

    # Categories
    resume_categories = categorize_skills(
        resume_skills
    )

    jd_categories = categorize_skills(
        jd_skills
    )

    # Matching
    resume_set = {
        normalize_text(skill)
        for skill in resume_skills
    }

    matched = []
    missing = []

    for skill in jd_skills:

        if normalize_text(skill) in resume_set:

            matched.append(skill)

        else:

            missing.append(skill)

    # Final result
    return {

        "resume_skills": resume_skills,

        "jd_skills": jd_skills,

        "matched_skills": matched,

        "missing_skills": missing,

        "resume_categories": resume_categories,

        "jd_categories": jd_categories

    }