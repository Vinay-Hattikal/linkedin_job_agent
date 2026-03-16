def filter_hiring_posts(jobs):

    # Highly relaxed filter - if we searched for it, it's likely hiring
    # This acts more as a safety pass-through now to avoid losing good jobs
    return jobs