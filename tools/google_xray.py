from ddgs import DDGS
from tools.search_utils import safe_ddg_search
from concurrent.futures import ThreadPoolExecutor

def search_google_jobs():
    # Use multiple broad queries to get high volume
    queries = [
        'site:linkedin.com/jobs "python" hiring',
        'site:naukri.com/job-listings python developer',
        'site:indeed.com/jobs/python',
        'site:glassdoor.co.in/Job/python-jobs',
        'python developer hiring India 2025'
    ]
    jobs = []
    def perform_search(q):
        try:
            return safe_ddg_search(q, 50)
        except Exception:
            return []

    with ThreadPoolExecutor(max_workers=5) as executor:
        all_results = list(executor.map(perform_search, queries))

    for results in all_results:
        for r in results:
            if r.get("href"):
                jobs.append({
                    "job_title": r.get("title", "Google Result"),
                    "link": r.get("href"),
                    "source": "Google X-Ray"
                })
    return jobs