
# AI Resume Analyzer

A Python Flask web application that analyzes resumes against a job description and provides an ATS-style score.

## Features

- Upload resumes in PDF and DOCX formats
- Extract resume information
- Match resume skills with job description skills
- Identify matched and missing skills
- Calculate an ATS-style score
- Generate resume improvement suggestions
- Save and view analysis history
- View average and highest ATS scores
- Delete previous analysis records

## Technologies Used

- Python
- Flask
- HTML and CSS
- SQLite
- pdfplumber
- python-docx

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

   cd ai-resume-analyzer

3. Create a virtual environment:

   python -m venv venv

4. Activate it on Windows:

   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Run the application:

   python app.py

7. Open this URL in your browser:

   http://127.0.0.1:5000

## Project Structure

- app.py: Flask application and routes
- database.py: Analysis history database operations
- modules/: Resume parsing, skill matching, ATS scoring and suggestions
- templates/: HTML pages
- static/: CSS and other static assets

## Disclaimer

The ATS score is an estimate based on this application's
scoring logic. It is not an official score from any
recruitment platform.


## Team Members

Member 1 : Naved Ahmad
Member 2 : Mohd Affan
Member 3 : Samiya Fatima
Member 4 : Nashra Absar
Member 5 : Nashra Mubeen
