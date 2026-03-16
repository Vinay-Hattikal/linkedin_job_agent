import re


def extract_recruiter_profile(text):

    matches = re.findall(r'https://www\.linkedin\.com/in/[^\s]+', text)

    if matches:
        return matches[0]

    return ""