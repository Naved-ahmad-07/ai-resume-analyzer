import pdfplumber
from docx import Document
import re

SKILLS = [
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
    "RESTful APIs",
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

def extract_text_from_file(file_path):
    if file_path.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_path)

    elif file_path.lower().endswith(".docx"):
        return extract_text_from_docx(file_path)

    return ""


def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text



def extract_email(text):

    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

    email = re.search(pattern, text)

    if email:
        return email.group()

    return None



def extract_phone(text):

    pattern = r"\b\d{10}\b"

    phone = re.search(pattern, text)

    if phone:
        return phone.group()

    return None



def extract_name(text):

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    # 1. Agar "Name: Rahul Sharma" format hai
    for line in lines:

        match = re.match(
            r"^name\s*[:\-]\s*(.+)$",
            line,
            re.IGNORECASE
        )

        if match:
            return match.group(1).strip()

    # 2. First few lines me name dhundo
    for line in lines[:10]:

        # Email/phone ko ignore karo
        if "@" in line:
            continue

        if re.search(r"\d", line):
            continue

        # Common headings ko ignore karo
        if line.lower() in [
            "resume",
            "curriculum vitae",
            "cv",
            "profile",
            "professional summary",
            "summary"
        ]:
            continue

        # Reasonable name: only letters, spaces, . and -
        if re.match(r"^[A-Za-z][A-Za-z .'-]{2,50}$", line):
            return line

    return None





def extract_skill(text):
    found = []

    text = text.lower()

    for skill in SKILLS:
        if skill.lower() in text:
            found.append(skill)

    return found





def extract_education(text):

    pattern = r"EDUCATION\s*(.*?)(?=EXPERIENCE|CERTIFICATIONS|ACHIEVEMENTS|$)"

    education = re.search(
        pattern,
        text,
        re.IGNORECASE | re.DOTALL
    )

    if education:
        return education.group(1).strip()

    return None


def extract_projects(text):

    pattern = r"PROJECTS\s*(.*?)(?=CERTIFICATIONS|EXPERIENCE|EDUCATION|ACHIEVEMENTS|$)"

    projects = re.search(
        pattern,
        text,
        re.IGNORECASE | re.DOTALL
    )

    if projects:
        return projects.group(1).strip()

    return None

def extract_resume(file_path):
    if file_path.lower().endswith(".pdf"):
        text = extract_text_from_pdf(file_path)
    elif file_path.lower().endswith(".docx"):
        text = extract_text_from_docx(file_path)
    else:
        return None
    name = extract_name(text)
    email = extract_email(text)
    phone = extract_phone(text)
    skill = extract_skill(text)
    edu = extract_education(text)
    projects = extract_projects(text)
    data = {
        "name":name,
        "email":email,
        "phone":phone,
        "skills":skill,
        "education":edu,
        "projects":projects,
        "text":text
    }
    return data






# Docx 
def extract_text_from_docx(docx_path):
    doc = Document(docx_path)
    text = ""
    for para in doc.paragraphs:
        text += para.text + "\n"
    return text

