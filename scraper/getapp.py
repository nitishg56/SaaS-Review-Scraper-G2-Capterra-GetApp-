from playwright.sync_api import sync_playwright
from utils.date_utils import is_within_range

class GetAppScraper:
    def __init__(self, company, start, end):
        self.company = company
        self.start = start
        self.end = end

    def scrape(self):
        reviews = []

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            page.goto(f"https://www.getapp.com/software/{self.company}/reviews/")
            page.wait_for_timeout(6000)

            cards = page.locator(".review").all()

            for card in cards:
                try:
                    title = card.locator("h3").inner_text()
                    review = card.locator(".review-text").inner_text()
                    date = card.locator("time").get_attribute("datetime")[:10]

                    if not is_within_range(date, self.start, self.end):
                        continue

                    reviews.append({
                        "title": title,
                        "review": review,
                        "date": date,
                        "source": "GetApp"
                    })
                except:
                    continue

            browser.close()

        return reviews
