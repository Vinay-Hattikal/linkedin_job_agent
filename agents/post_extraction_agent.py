from tools.linkedin_scraper import extract_post_content


def extract_posts(post_list):

    extracted = []

    for post in post_list:

        try:

            data = extract_post_content(post["link"])

            extracted.append(data)

        except Exception as e:

            print("Failed to scrape:", post["link"])

    return extracted