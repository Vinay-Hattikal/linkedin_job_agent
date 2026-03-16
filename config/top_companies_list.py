TOP_COMPANIES = [
    # Startups & Unicorns
    "Zomato", "Swiggy", "Cred", "Paytm", "Ola", "Razorpay", "Meesho", "Unacademy", "BYJU'S", "Oyo",
    "Pharmeasy", "Groww", "Dream11", "Postman", "BrowserStack", "Freshworks", "Chargebee", "Zenoti",
    "Zoho", "InMobi", "DailyHunt", "ShareChat", "Lenskart", "FirstCry", "Delhivery", "PolicyBazaar",
    "Nykaa", "BigBasket", "Udaan", "Spinny", "Cars24", "Pristyn Care", "ElasticRun", "Xpressbees",
    "Livspace", "Lead School", "Darwinbox", "Hasura", "Fractal Analytics", "Amagi", "Games24x7",
    
    # IT Services & MNCs (India focus)
    "TCS", "Infosys", "Wipro", "HCLTech", "Tech Mahindra", "LTIMindtree", "Cognizant India", "Accenture India",
    "Capgemini India", "IBM India", "Oracle India", "Microsoft India", "Google India", "Amazon India",
    "Flipkart", "PhonePe", "Adobe India", "Salesforce India", "SAP India", "Cisco India", "Intel India",
    "Nvidia India", "Qualcomm India", "AMD India", "Dell India", "HP India", "Samsung Research India",
    
    # Product & Engineering Hubs
    "Uber India", "Lyft India", "Grab India", "Gojek India", "ServiceNow India", "Atlassian India",
    "Twilio India", "Stripe India", "Arista Networks India", "Juniper Networks India", "NetApp India",
    "VMware India", "Red Hat India", "Citrix India", "Akamai India", "Autodesk India", "Synopsis India",
    "Cadence India", "ARM India", "Western Digital India", "Micron India", "Honeywell India", "GE India",
    
    # Financial Services & Fintech
    "HDFC Bank", "ICICI Bank", "Axis Bank", "Kotak Mahindra Bank", "JPMorgan India", "Goldman Sachs India",
    "Morgan Stanley India", "Barclays India", "Standard Chartered India", "HSBC India", "Deutsche Bank India"
]

def get_company_queries():
    queries = []
    # Mix of direct site searches and broad hiring queries for these companies
    for company in TOP_COMPANIES[:40]: # Use first 40 for speed in one run
        queries.append(f'site:*.com/careers "{company}" python')
        queries.append(f'"{company}" hiring software engineer India')
    return queries
