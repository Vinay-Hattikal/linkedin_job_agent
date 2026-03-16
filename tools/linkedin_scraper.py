from playwright.sync_api import sync_playwright


def extract_post_content(url):

    data = {}

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(url, timeout=60000)

        page.wait_for_timeout(5000)

        text = page.inner_text("body")

        data["content"] = text
        data["url"] = url

        browser.close()

    return data