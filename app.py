from flask import Flask,render_template,request
import os
from werkzeug.utils import secure_filename
from modules.resume_parser import extract_resume,extract_skill
from modules.skill_matcher import match_skills,extract_skills_from_text
app = Flask(__name__)
upload_folder = "uploads"
allowed_extention = {"pdf","doc","docx"}
app.config["upload_folder"] = upload_folder
def allowed_file(filename):
    return (
        "." in filename and
        filename.rsplit(".", 1)[1].lower() in allowed_extention
    )
@app.route("/", methods=["GET","POST"])
def home():
    if request.method == "POST":
        uploaded_file =  request.files["Resume"]
        job_description = request.form["job_description"]
        if uploaded_file.filename == "":
            return render_template (
                "index.html",
                message="Please select a file."
            )
        if not allowed_file(uploaded_file.filename):
            return render_template (
                "index.html",
                message="Invalid file type. Please upload PDF, DOC or DOCX only."
            )
        filename = secure_filename(uploaded_file.filename)
        file_path = os.path.join(app.config["upload_folder"],filename)
        uploaded_file.save(file_path)
        resume_text = extract_resume(file_path)
        resume_skill = resume_text.get("skill")
        jd_skills = extract_skills_from_text(job_description)
        result = match_skills(resume_skill,jd_skills)
        return render_template (
            "index.html",
            message=f"File Received : {uploaded_file.filename}",
            op = f"matched_skills: {result.get("matched_skills")} \n missing_skills: {result.get("missing_skills")}"
        )
    return render_template("index.html")
if __name__== "__main__":
    app.run(debug=True)