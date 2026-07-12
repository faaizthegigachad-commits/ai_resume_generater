from flask import Flask, request, render_template, Response
from dotenv import load_dotenv
from ai3 import generate_resume
from ai4 import create_docx
from flask import send_file



load_dotenv()

load_dotenv()

app = Flask(__name__)
@app.route("/download_docx")
def download_docx():

    filename = create_docx(latest_resume)

    return send_file(
        filename,
        as_attachment=True,
        download_name="JobMatch_Resume.docx"
    )
latest_resume = ""

HTML = """
YOUR ENTIRE WEBSITE HTML HERE
"""

@app.route("/", methods=["GET", "POST"])
def home():

    global latest_resume

    output = ""
    resume_info = ""
    job_description = ""

    if request.method == "POST":

        resume_info = request.form.get("resume_info", "").strip()
        job_description = request.form.get("job_description", "").strip()

        if resume_info and job_description:

            output = generate_resume(
                resume_info,
                job_description

            )
            latest_resume = output

            latest_resume = output

    return render_template(
        "index.html",
        output=output,
        resume_info=resume_info,
        job_description=job_description
    )




if __name__ == "__main__":
    app.run(debug=True)