from ddgs import DDGS
from tools.search_utils import safe_ddg_search
from config.top_companies_list import get_company_queries
from concurrent.futures import ThreadPoolExecutor

def search_company_careers():
    queries = get_company_queries()
    jobs = []

    def perform_search(q):
        try:
            # High volume per company search
            results = safe_ddg_search(q, 30, timelimit='w')
            return results
        except:
            return []

    print("Searching Top Company Career Portals...")
    # Parallelize company searches
    with ThreadPoolExecutor(max_workers=10) as executor:
        all_results = list(executor.map(perform_search, queries))

    for results in all_results:
        for r in results:
            if r.get("href"):
                jobs.append({
                    "job_title": r.get("title", "Company Career Post"),
                    "link": r.get("href"),
                    "source": "Direct Company Portal"
                })
    
    print(f"Direct Company Scraping found {len(jobs)} candidates.")
    return jobs
