from tools.serpapi_search import search_linkedin_posts
from tools.search_queries import queries


def discover_recruiter_posts():

    all_posts = []
    seen_links = set()

    for query in queries:

        results = search_linkedin_posts(query)

        for r in results:

            if r["link"] not in seen_links:

                seen_links.add(r["link"])
                all_posts.append(r)

    return all_posts