import re

def extract_apply_link(text):
    # More robust regex for finding URLs
    urls = re.findall(r'(https?://[^\s<>"]+)', text)
    
    # Priority domains for job applications
    priority_patterns = [
        r'careers\.', r'jobs\.', r'apply', r'lever\.co', r'greenhouse\.io', 
        r'workday', r'naukri\.com/job', r'linkedin\.com/jobs/view',
        r'forms\.gle', r'docs\.google\.com/forms', r'myworkdayjobs', r'smartrecruiters\.com',
        r'breezy\.hr', r'recruitee\.com', r'ashbyhq\.com', r'taleo\.net'
    ]

    found_links = []
    for u in urls:
        # Clean the URL
        u = u.split('?')[0].rstrip('.,;)]}/')
        
        # Skip generic site links and common non-job links
        if any(x in u.lower() for x in ["facebook.com", "twitter.com", "instagram.com", "linkedin.com/company", "youtube.com"]):
            continue
            
        if any(re.search(p, u.lower()) for p in priority_patterns):
            found_links.append(u)

    # Return the first high-priority link found
    if found_links:
        # Prefer specific job listing pages
        specific_links = [l for l in found_links if any(x in l.lower() for x in ['view', 'listing', 'job', 'apply', 'career'])]
        return specific_links[0] if specific_links else found_links[0]
    
    # Fallback to the first URL that seems like a subpage
    for u in urls:
        u = u.split('?')[0].rstrip('.,;)]}/')
        if len(u.split('/')) > 3: 
            return u
            
    return urls[0] if urls else ""