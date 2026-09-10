def generate_suggestions(result, resume_data, ats_score):

    suggestions = []
    missing_skills = result.get("missing_skills", [])
    resume_text_lower = resume_data.get("text", "").lower()

    for skill in missing_skills:
        if skill.lower() == "docker":

            suggestions.append(
                "Consider adding Docker-related skills if you have experience."
            )

        elif skill.lower() == "git":

            suggestions.append(
                "Mention Git under your technical skills if you have experience."
            )

        elif skill.lower() == "rest api":

            suggestions.append(
                "Highlight REST API projects or experience if applicable."
            )

        elif skill.lower() == "python":

            suggestions.append(
                "Mention your Python projects or practical experience."
            )

        else:

            suggestions.append(
                f"Consider adding {skill} to your resume if you have relevant experience."
            )


    if "project" not in resume_text_lower:

        suggestions.append(
            "Add a Projects section to showcase your practical work."
        )


    if "certification" not in resume_text_lower:

        suggestions.append(
            "Add a Certifications section if you have completed relevant certifications."
        )

    if "email" not in resume_text_lower and "@" not in resume_text_lower:

        suggestions.append(
            "Add a professional email address to your resume."
        )

    if ats_score < 60:

        suggestions.append(
            "Your ATS score is low. Focus on matching relevant skills and improving resume sections."
        )

    elif ats_score < 80:

        suggestions.append(
            "Your resume has room for improvement. Add relevant skills and strengthen your resume sections."
        )


    return suggestions