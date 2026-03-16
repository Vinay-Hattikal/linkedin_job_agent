from config.job_keywords import ROLES, TECH_STACK

def build_search_queries():
    queries = []
    
    # Target Indian locations specifically
    roles_to_check = ROLES[:8]
    locations = ["India", "Bangalore", "Pune", "Hyderabad", "Noida", "Mumbai"]
    
    for role in roles_to_check:
        for loc in locations[:3]: 
            # X-Ray queries for career pages
            queries.append(f'site:*.com/careers "{role}" {loc}')
            # Targeted LinkedIn Jobs (not just posts)
            queries.append(f'site:linkedin.com/jobs "{role}" {loc}')
            # Targeted Naukri
            queries.append(f'site:naukri.com/job-listings "{role}" {loc}')
        
    for tech in TECH_STACK[:5]:
        queries.append(f'site:*.com/careers "{tech} developer" India')
    
    return list(set(queries))