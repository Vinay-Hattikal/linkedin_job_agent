from tools.page_scraper import scrape_page
from tools.linkedin_post_parser import extract_recruiter_from_link
from tools.apply_link_extractor import extract_apply_link
from tools.recruiter_profile_extractor import extract_recruiter_profile

from langchain_groq import ChatGroq
import json
import re
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0, groq_api_key=os.getenv("GROQ_API_KEY"))

# FAST REGEX PRE-FILTER FOR SPEED
RELEVANT_KEYWORDS = re.compile(r"python|software|developer|engineer|backend|django|flask|fastapi|machine learning|data science", re.IGNORECASE)
INDIA_TARGETS = re.compile(r"india|bangalore|bengaluru|pune|hyderabad|noida|gurgaon|mumbai|chennai|delhi", re.IGNORECASE)

def extract_job_details(job):
    link = job.get("link")
    if not link or "google.com" in link:
        return None

    try:
        text = scrape_page(link)
        if not text or len(text) < 150:
            return None

        # 1. FAST REGEX REJECTION (Save LLM cost/time)
        if not RELEVANT_KEYWORDS.search(text):
            return None
        
        if not INDIA_TARGETS.search(text):
            return None

        # 2. ENHANCED PROMPT FOR RELEVANCE & APPLY LINKS
        prompt = f"""
Analyze this text and extract job details for a Python/Software role in India. 
If it's NOT a job post, NOT in India, or NOT tech-related, return null.

Return JSON:
{{
  "job_title": "",
  "company": "",
  "location": "",
  "apply_link": "EXTRACT THE DIRECT APPLY OR CAREER LINK FROM TEXT",
  "relevance_score": 1-10 (10=perfect match for Python/Tech Dev),
  "is_genuine": true/false (true if company and role are clear),
  "posted_time": "",
  "job_description": "2 sentence summary"
}}

Text: {text[:2500]}
Return JSON only.
"""
        result = llm.invoke(prompt)
        
        try:
            data = json.loads(result.content)
            if not data or data.get("relevance_score", 0) < 6: 
                return None
            
            # Final India Check
            loc = str(data.get("location", "")).lower()
            if not INDIA_TARGETS.search(loc) and "india" not in loc:
                return None

            # Enrich with discovered link if AI link is missing or generic
            ai_apply = data.get("apply_link", "")
            if len(ai_apply) < 10 or any(x in ai_apply for x in ["not found", "tbd", "n/a"]):
                data["apply_link"] = extract_apply_link(text) or link
                
            data["post_link"] = link
            data["source"] = job.get("source", "Unknown")
            return data
        except:
            return None
    except:
        return None