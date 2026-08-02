# main.py
from modules.skill_matcher import extract_skills_from_text, match_skills

# Member 2 se aane wala sample input (Resume Data)
member2_resume_skills = ["Python", "Flask", "SQL"]

# Task 2: sample_jd.txt file read karna
with open("sample_jd.txt", "r") as file:
    jd_text = file.read()

# Task 3: Job Description me se skills extract karna
jd_skills = extract_skills_from_text(jd_text)

# Task 4 & 5: Skills Compare karna aur Dictionary return karna
output_result = match_skills(member2_resume_skills, jd_skills)

print("--- Output Dictionary ---")
print(output_result)

# Task 6: Edge Case Testing
print("\n--- Running Test Cases ---")
print("1. Empty Resume Test:", match_skills([], ["Python", "SQL"]))
print("2. Empty JD Test:", match_skills(["Python", "SQL"], []))
print("3. Full Match Test:", match_skills(["Python", "Flask", "SQL"], ["Python", "Flask", "SQL"]))