from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
import json
import re

# fast local model
llm = ChatOllama(model="llama3")

prompt = PromptTemplate.from_template("""
Extract job information from the following hiring post.

Return ONLY a valid JSON object.

Fields required:

job_title
company
location
salary
experience
freshness
recruiter_name
recruiter_profile
recruiter_post
apply_link
email
remote
job_description

Post:
{text}
""")

def clean_json(text):

    # remove markdown code blocks
    text = re.sub(r"```json|```", "", text)

    # find first JSON object
    match = re.search(r"\{.*\}", text, re.DOTALL)

    if match:
        return match.group()

    return text


def analyze_post(text):

    chain = prompt | llm

    result = chain.invoke({"text": text})

    cleaned = clean_json(result.content)

    try:
        return json.loads(cleaned)
    except:
        return {
            "job_title": "",
            "company": "",
            "location": "",
            "salary": "",
            "experience": "",
            "freshness": "",
            "recruiter_name": "",
            "recruiter_profile": "",
            "recruiter_post": "",
            "apply_link": "",
            "email": "",
            "remote": "",
            "job_description": ""
        }