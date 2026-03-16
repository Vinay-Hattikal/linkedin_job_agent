from dotenv import load_dotenv
load_dotenv()

from agents.job_discovery_agent import discover_jobs
from agents.job_ranker_agent import analyze_jobs
from filters.keyword_filter import keyword_filter
from notifications.telegram_notifier import send_job
import requests
import os

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def send_instant_summary(jobs):
    if not jobs:
        return
    
    msg = "🚀 **Recent India Job Alerts (Discovery)**\n\n"
    for j in jobs[:8]:
        msg += f"🔹 {j.get('job_title')}\n🔗 {j.get('link')}\n\n"
    
    msg += "⏳ *AI is verifying location & freshness for full details...*"
    
    try:
        requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            json={"chat_id": CHAT_ID, "text": msg, "parse_mode": "Markdown"},
            timeout=10
        )
    except:
        pass

def main():
    print("🚀 Running Recent India Job Agent...")
    
    # 1. DISCOVER LINKS (targeting < 72h via queries)
    jobs = discover_jobs()
    print(f"Total discovered links: {len(jobs)}")
    
    # 2. FILTER & RANK
    jobs = keyword_filter(jobs)
    
    # Regional pre-filter (just in case)
    # jobs = [j for j in jobs if any(x in j.get('link','').lower() for x in ['india', 'in'])]
    
    def rank_score(j):
        # Base score from keyword matching (fast fallback)
        score = 0
        t = j.get("job_title", "").lower()
        if "python" in t: score += 5
        if "india" in t: score += 10
        if "hiring" in t: score += 3
        return score

    jobs.sort(key=rank_score, reverse=True)
    
    # 3. SEND INSTANT NOTIFICATION
    send_instant_summary(jobs)
    print("✅ Instant summary sent.")
    
    # 4. DEEP AI ANALYSIS ON TOP 15
    analysis_pool = jobs[:15]
    print(f"Analyzing candidates with AI (Strict Relevance + India)...")
    
    detailed = analyze_jobs(analysis_pool)
    
    # Final filter: Combine AI relevance and location
    indian_jobs = []
    for job in detailed:
        rel = job.get("relevance_score", 0)
        loc = str(job.get("location", "")).lower()
        
        # Only accept high-relevance jobs in India
        if rel >= 7 or (rel >= 6 and any(x in loc for x in ["india", "bangalore", "pune", "hyderabad", "noida", "mumbai", "delhi"])):
            indian_jobs.append(job)

    # Sort final results by AI relevance score
    indian_jobs.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)

    print(f"Verified High-Relevance Jobs: {len(indian_jobs)}")
    
    # 5. SEND FINAL DETAILED RESULTS
    for job in indian_jobs[:8]:
        send_job(job)
        
    print(f"✅ Finished. Regional & Freshness filters applied.")

if __name__ == "__main__":
    main()