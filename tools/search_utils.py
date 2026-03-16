from ddgs import DDGS
import time
import random

def safe_ddg_search(query, max_results=20, timelimit='w'):
    try:
        # Avoid zero results by ensuring a small delay
        time.sleep(random.uniform(0.5, 1.5))
        
        with DDGS() as ddgs:
            # Using timelimit='w' for last week, as 'd' might be too narrow
            # AI will then filter for the exact 72h requirement
            results = list(ddgs.text(query, max_results=max_results, timelimit=timelimit))
            return results
    except Exception as e:
        print(f"DuckDuckGo error for '{query[:30]}...': {e}")
        return []