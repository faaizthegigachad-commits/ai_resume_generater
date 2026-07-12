from langchain_google_genai import ChatGoogleGenerativeAI
from ai2 import build_prompt
from dotenv import load_dotenv

load_dotenv()
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.2
)

def generate_resume(resume_info, job_description):

    prompt = build_prompt(resume_info, job_description)

    response = llm.invoke(prompt)

    html = response.content.strip()

    html = html.replace("```html", "")
    html = html.replace("```", "")

    return html