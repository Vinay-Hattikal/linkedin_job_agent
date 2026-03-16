import re


def extract_recruiter_from_link(url):

    try:

        parts = url.split("/")

        for p in parts:

            if "-" in p and "activity" not in p:

                name = p.replace("-", " ")

                return name.title()

    except:
        pass

    return "Unknown"