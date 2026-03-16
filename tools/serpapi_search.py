from duckduckgo_search import DDGS


def search_linkedin_posts(query):

    posts = []

    with DDGS() as ddgs:

        results = ddgs.text(query, max_results=20)

        for r in results:

            link = r.get("href")

            if link and "linkedin.com" in link:

                posts.append({
                    "title": r.get("title"),
                    "link": link
                })

    return posts