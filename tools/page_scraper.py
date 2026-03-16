import requests
from bs4 import BeautifulSoup


def scrape_page(url):

    try:

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        r = requests.get(url, headers=headers, timeout=10)

        soup = BeautifulSoup(r.text, "html.parser")

        # Extract Meta description for fast info
        meta_desc = soup.find("meta", attrs={"name": "description"})
        meta_desc = meta_desc["content"] if meta_desc else ""

        # Extract OG Title
        og_title = soup.find("meta", property="og:title")
        og_title = og_title["content"] if og_title else ""

        text = f"Title: {og_title}\nMeta: {meta_desc}\nContent: " + soup.get_text(" ", strip=True)

        return text[:5000]

    except:

        return ""