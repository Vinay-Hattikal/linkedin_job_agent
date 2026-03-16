from config.job_keywords import ROLES, TECH_STACK

def keyword_filter(jobs):
    # EXTREMELY RELAXED for volume
    # Only drop if truly irrelevant
    filtered = []
    keywords = ["python", "software", "dev", "eng", "hiring", "job", "career", "tech"]
    
    for job in jobs:
        title = job.get("job_title", "").lower()
        if any(k in title for k in keywords):
            filtered.append(job)
        elif "linkedin.com" in job.get("link", "") or "naukri.com" in job.get("link", ""):
            filtered.append(job) # Trust the source
            
    return filtered