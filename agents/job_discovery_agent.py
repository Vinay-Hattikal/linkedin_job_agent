from tools.search_utils import safe_ddg_search
from tools.query_builder import build_search_queries
from filters.keyword_filter import keyword_filter
from filters.deduplicate import remove_duplicates
from concurrent.futures import ThreadPoolExecutor

def discover_jobs():
    jobs = []
    print("--- 🔍 Starting Targeted Job Discovery ---")
    
    queries = build_search_queries()
    print(f"Executing {len(queries)} targeted search queries...")

    def perform_search(q):
        try:
            # Determine source from query
            source = "General Search"
            if "linkedin.com/jobs" in q: source = "LinkedIn Jobs"
            elif "naukri.com" in q: source = "Naukri"
            elif "careers" in q: source = "Career Page"
            
            results = safe_ddg_search(q, 15)
            return [{"job_title": r.get("title", ""), "link": r.get("href", ""), "source": source} for r in results]
        except Exception:
            return []

    with ThreadPoolExecutor(max_workers=10) as executor:
        all_results = list(executor.map(perform_search, queries))

    for results in all_results:
        for r in results:
            if r.get("link"):
                jobs.append(r)

    jobs = remove_duplicates(jobs)
    print(f"After deduplication: {len(jobs)}")

    jobs = keyword_filter(jobs)
    print(f"After keyword filter: {len(jobs)}")

    return jobs