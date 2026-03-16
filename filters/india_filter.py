INDIA_KEYWORDS = [
    "india",
    "bangalore",
    "bengaluru",
    "hyderabad",
    "pune",
    "chennai",
    "delhi",
    "gurgaon",
    "noida",
    "mumbai",
    "kolkata",
    "india remote",
]

REMOTE_KEYWORDS = [
    "remote",
    "work from home",
    "wfh"
]


def filter_india_jobs(jobs):

    filtered = []

    for job in jobs:

        text = (job.get("title","") + " " + job.get("link","")).lower()

        # keep if India keyword
        if any(k in text for k in INDIA_KEYWORDS):
            filtered.append(job)
            continue

        # keep LinkedIn remote jobs (many are India remote)
        if "linkedin.com" in job.get("link","") and any(r in text for r in REMOTE_KEYWORDS):
            filtered.append(job)

    return filtered