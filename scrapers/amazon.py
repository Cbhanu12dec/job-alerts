from scrapers.base import BaseScraper, Job
from storage.seen_store import load_seen_ids, save_seen_ids
from selenium.webdriver.common.by import By
import time

AMAZON_URL = "https://www.amazon.jobs/en/search?base_query=Software&sort=recent"

class AmazonScraper(BaseScraper):
    def _load_seen(self):
        return load_seen_ids(self.seen_file)

    def _save_seen(self, seen):
        save_seen_ids(self.seen_file, seen)

    def scrape(self, driver):
        seen = self._load_seen()
        new_jobs = []

        driver.get(self.url)
        time.sleep(15)

        # Example selector – will adjust later
        cards = driver.find_elements(By.CSS_SELECTOR, "div.job-tile")

        for card in cards:
            try:
                title = card.find_element(By.CSS_SELECTOR, "h3").text
                job_url = card.find_element(By.TAG_NAME, "a").get_attribute("href")
                job_id = job_url.split("/")[-1]

                if job_id not in seen:
                    new_jobs.append(
                        Job(job_id=job_id, title=title, location="Unknown", url=job_url, source=self.name)
                    )
                    seen.add(job_id)
            except:
                continue

        self._save_seen(seen)
        return new_jobs

def make_amazon_scraper(get_seen_file):
    return AmazonScraper(
        name="Amazon",
        url=AMAZON_URL,
        seen_file=get_seen_file("amazon")
    )
