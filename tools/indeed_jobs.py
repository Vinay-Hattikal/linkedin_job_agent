import requests
from bs4 import BeautifulSoup

def search_indeed_jobs(query="python developer India"):
    # Indeed is hard to scrape with requests due to Cloudflare, but we'll try a fallback
    url = f"https://www.indeed.com/jobs?q={query}&l=India&sort=date"
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        jobs = []
        # Standardized keys
        for card in soup.select(".job_seen_beacon"):
            title = card.select_one("h2")
            link = card.select_one("a")
            if title and link:
                jobs.append({
                    "job_title": title.text.strip(),
                    "link": "https://indeed.com" + link["href"],
                    "source": "Indeed"
                })
        return jobs
    except:
        return []