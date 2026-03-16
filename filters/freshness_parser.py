import re


def is_recent(posted_text):

    if not posted_text:
        return False

    text = posted_text.lower()

    if "hour" in text:
        return True

    if "today" in text:
        return True

    match = re.search(r'(\d+)\s*day', text)

    if match:

        days = int(match.group(1))

        if days <= 2:
            return True

    return False


def filter_recent_jobs(jobs):

    recent = []

    for job in jobs:

        if is_recent(job.get("posted_time", "")):
            recent.append(job)

    return recent