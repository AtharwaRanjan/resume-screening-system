from flask import Flask, render_template, request
import os
from PyPDF2 import PdfReader
from model.similarity import calculate_similarity
from model.skill_extractor import extract_skills

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() if page.extract_text() else ""
    return text

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    resume_skills = []
    jd_skills = []
    matched_skills = []
    missing_skills = []

    if request.method == "POST":
        file = request.files["resume"]
        job_desc = request.form["job_description"]

        if file:
            file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
            file.save(file_path)

            resume_text = extract_text_from_pdf(file_path)

            # similarity score
            score = calculate_similarity(resume_text, job_desc)

            # extract skills
            resume_skills = extract_skills(resume_text)
            jd_skills = extract_skills(job_desc)

            # matched skills
            matched_skills = list(set(resume_skills) & set(jd_skills))

            # missing skills
            missing_skills = list(set(jd_skills) - set(resume_skills))

    return render_template(
        "index.html",
        score=score,
        resume_skills=resume_skills,
        jd_skills=jd_skills,
        matched_skills=matched_skills,
        missing_skills=missing_skills
    )

if __name__ == "__main__":
    app.run(debug=True)