
from flask import Flask,render_template,request,redirect
import os
from werkzeug.utils import secure_filename
from modules.resume_parser import extract_resume,extract_text_from_file
from modules.skill_matcher import match_skills
from modules.ats_calculator import calculate_ats_score, calculate_contact_score, calculate_section_score, calculate_skill_match
from modules.suggestions import generate_suggestions 
from database import create_table, save_analysis, get_analysis_history, delete_analysis, get_analysis_stats
app = Flask(__name__)
create_table()
upload_folder = "uploads"
os.makedirs(upload_folder, exist_ok=True)
allowed_extention = {"pdf","docx"}
app.config["upload_folder"] = upload_folder
def allowed_file(filename):
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in allowed_extention
    )
@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        uploaded_file = request.files.get("Resume")
        job_description = request.form.get("job_description", "").strip()
        if not job_description:
            return render_template(
                "index.html",
                message="Please enter a job description."
            )
        if uploaded_file is None or uploaded_file.filename == "":
            return render_template (
                "index.html",
                message="Please select a file."
            )
        if not allowed_file(uploaded_file.filename):
            return render_template (
                "index.html",
                message="Invalid file type. Please upload PDF or DOCX only."
            )
        filename = secure_filename(uploaded_file.filename)
        file_path = os.path.join(app.config["upload_folder"],filename)
        uploaded_file.save(file_path)
        resume_data = extract_resume(file_path)
        result = match_skills(resume_data,job_description)
        skill_match = calculate_skill_match(result)

        section_score = calculate_section_score(resume_data)

        contact_score = calculate_contact_score(resume_data)
        score = calculate_ats_score(skill_match, section_score, contact_score)
        result.update(score)
        suggestions = generate_suggestions(result,resume_data,score.get("ats_score", 0))
        suggestions_list = suggestions
        
        save_analysis(
        candidate_name=resume_data.get("name", "Unknown"),
        email=resume_data.get("email", ""),
        ats_score=score.get("ats_score", 0),
        matched_skills=result.get("matched_skills", []),
        missing_skills=result.get("missing_skills", [])
        )
        
        return render_template(
        "index.html",

        message=f"File Received: {uploaded_file.filename}",

        resume_data=resume_data,

        matched_skills=result.get("matched_skills", []),

        missing_skills=result.get("missing_skills", []),

        jd_skills=result.get("jd_skills", []),

        resume_categories=result.get("resume_categories", {}),

        jd_categories=result.get("jd_categories", {}),

        ats_score=score.get("ats_score", 0),

        skill_match=score.get("skill_match", 0),

        section_score=score.get("section_score", 0),

        contact_score=score.get("contact_score", 0),

        suggestions_list=suggestions_list
    )
    return render_template("index.html")
@app.route("/history")
def history():
    records = get_analysis_history()
    stats = get_analysis_stats()
    return render_template("history.html", records=records, stats=stats)
@app.route("/delete/<int:analysis_id>", methods=["POST"])
def delete_history(analysis_id):
    delete_analysis(analysis_id)
    return redirect("/history")
if __name__== "__main__":
    app.run(debug=True)