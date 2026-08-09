import ast
from flask import Flask,render_template,request
import os
from werkzeug.utils import secure_filename
from modules.resume_parser import extract_resume,extract_text_from_file
from modules.skill_matcher import match_skills
from modules.ats_calculator import calculate_ats_score
from modules.suggestions import generate_suggestions 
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
        resume_data = extract_resume(file_path)
        resume_text = extract_text_from_file(file_path)
        result = match_skills(resume_text,job_description)
        score = calculate_ats_score(result,resume_text)
        result.update(score)
        suggestions = generate_suggestions(result,resume_text)
        real_list = ast.literal_eval(suggestions)
        suggestions_list = [s for s in real_list if s]
        return render_template (
            "index.html",
            message=f"File Received : {uploaded_file.filename}",
            op = f"matched_skills: {result.get("matched_skills")} \n missing_skills: {result.get("missing_skills")}",
            ats_score = f"ATS Score : {score.get("ats_score")}",
            suggestions_list = suggestions_list
        )
    return render_template("index.html")
if __name__== "__main__":
    app.run(debug=True)