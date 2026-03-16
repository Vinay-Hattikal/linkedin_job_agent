from ddgs import DDGS
from tools.search_utils import safe_ddg_search
from concurrent.futures import ThreadPoolExecutor

def search_naukri_jobs():
    queries = [
        'site:naukri.com/job-listings "python" hiring',
        'site:naukri.com/job-listings "developer" jobs',
        'site:naukri.com/job-listings "backend"',
        'site:naukri.com/job-listings "software engineer"'
    ]
    jobs = []
    def perform_search(q):
        try:
            return safe_ddg_search(q, 50)
        except:
            return []

    with ThreadPoolExecutor(max_workers=4) as executor:
        all_results = list(executor.map(perform_search, queries))

    for results in all_results:
        for r in results:
            if r.get("href") and "job-listings" in r["href"]:
                jobs.append({
                    "job_title": r.get("title", "Naukri Job"),
                    "link": r["href"],
                    "source": "Naukri"
                })
    return jobs