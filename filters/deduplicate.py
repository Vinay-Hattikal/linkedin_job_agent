def remove_duplicates(jobs):

    seen = set()

    unique = []

    for job in jobs:

        link = job.get("link")

        if link and link not in seen:

            seen.add(link)

            unique.append(job)

    return unique