import argparse
from datetime import datetime
from scraper.g2 import G2Scraper
from scraper.capterra import CapterraScraper
from scraper.getapp import GetAppScraper
from utils.file_utils import save_json

def main():
    parser = argparse.ArgumentParser(description="SaaS Review Scraper")
    parser.add_argument("--company", required=True)
    parser.add_argument("--source", required=True, choices=["g2", "capterra", "getapp"])
    parser.add_argument("--start", required=True)
    parser.add_argument("--end", required=True)

    args = parser.parse_args()

    start_date = datetime.strptime(args.start, "%Y-%m-%d")
    end_date = datetime.strptime(args.end, "%Y-%m-%d")

    scrapers = {
        "g2": G2Scraper,
        "capterra": CapterraScraper,
        "getapp": GetAppScraper
    }

    scraper = scrapers[args.source](args.company, start_date, end_date)
    reviews = scraper.scrape()

    save_json(reviews, "output.json")
    print(f"✅ {len(reviews)} reviews saved to output.json")

if __name__ == "__main__":
    main()
