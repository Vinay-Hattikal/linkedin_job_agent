def filter_recent_jobs(jobs):

    recent = []

    for job in jobs:

        text = str(job).lower()

        if (
            "hour" in text
            or "today" in text
            or "1 day" in text
            or "2 day" in text
            or "just now" in text
        ):

            recent.append(job)

    return recent