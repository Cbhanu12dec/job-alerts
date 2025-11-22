from typing import List

from config import create_driver, get_seen_file
from scrapers.base import BaseScraper, Job
from scrapers.microsoft import make_microsoft_scrapers
from scrapers.amazon import make_amazon_scraper
# from scrapers.apple import make_apple_scraper
# from scrapers.meta import make_meta_scraper
# from scrapers.google import make_google_scraper
# from scrapers.netflix import make_netflix_scraper

from notifications.email_notifier import send_jobs_email
from notifications.whatsapp_notifier import send_jobs_whatsapp

def collect_scrapers() -> List[BaseScraper]:
    scrapers: List[BaseScraper] = []
    scrapers.extend(make_microsoft_scrapers(get_seen_file))
    scrapers.append(make_amazon_scraper(get_seen_file))
    # scrapers.append(make_apple_scraper(get_seen_file))
    # scrapers.append(make_meta_scraper(get_seen_file))
    # scrapers.append(make_google_scraper(get_seen_file))
    # scrapers.append(make_netflix_scraper(get_seen_file))
    return scrapers

def main():
    driver = create_driver()
    try:
        scrapers = collect_scrapers()
        for scraper in scrapers:
            print(f"🔎 Running scraper: {scraper.name}")
            new_jobs: List[Job] = scraper.scrape(driver)
            if not new_jobs:
                print(f"📭 No new jobs for {scraper.name}")
                continue

            print(f"🆕 Found {len(new_jobs)} new jobs for {scraper.name}")
            send_jobs_email(scraper.name, new_jobs)
            # send_jobs_whatsapp(scraper.name, new_jobs)
    finally:
        driver.quit()
        print("✅ Done. Browser closed.")

if __name__ == "__main__":
    main()
