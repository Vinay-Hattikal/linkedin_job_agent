from concurrent.futures import ThreadPoolExecutor
from agents.job_extraction_agent import extract_job_details

def analyze_jobs(jobs):
    results = []
    # Aggressive concurrency for 100+ candidates
    # Workers increased to 30 to handle heavy parallel extraction
    with ThreadPoolExecutor(max_workers=15) as executor:
        data = list(executor.map(extract_job_details, jobs))

    for r in data:
        if r:
            results.append(r)

    # Return top candidates discovered
    return results