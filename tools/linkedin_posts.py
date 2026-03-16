from ddgs import DDGS
from tools.search_utils import safe_ddg_search
from concurrent.futures import ThreadPoolExecutor

def search_linkedin_posts():
    queries = [
        'site:linkedin.com/posts "hiring" "python"',
        'site:linkedin.com/posts "hiring" "developer"',
        'site:linkedin.com/posts "looking for" "engineer"',
        'site:linkedin.com/posts "we are hiring" "software"',
        'site:linkedin.com/posts "open role" "tech"',
        'site:linkedin.com/posts "hiring" "intern"',
        'site:linkedin.com/posts "hiring" "bangalore"',
        'site:linkedin.com/posts "hiring" "pune"'
    ]

    jobs = []
    def perform_search(q):
        try:
            return safe_ddg_search(q, 70) # High volume
        except Exception:
            return []

    with ThreadPoolExecutor(max_workers=8) as executor:
        all_results = list(executor.map(perform_search, queries))

    for results in all_results:
        for r in results:
            if r.get("href"):
                jobs.append({
                    "job_title": r.get("title", "LinkedIn Post"),
                    "link": r.get("href"),
                    "source": "LinkedIn Post"
                })
    return jobs