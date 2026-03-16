from agents.job_analyzer_agent import analyze_post
from concurrent.futures import ThreadPoolExecutor


def analyze_posts(posts):

    results = []

    # keep only posts that contain text
    valid_posts = [p for p in posts if isinstance(p, dict)]

    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = []

        for p in valid_posts:

            text = (
                p.get("content")
                or p.get("text")
                or p.get("title")
                or ""
            )

            if text.strip():
                futures.append(
                    executor.submit(analyze_post, text)
                )

        for f in futures:
            try:
                results.append(f.result())
            except Exception as e:
                print("AI analysis failed:", e)

    return results