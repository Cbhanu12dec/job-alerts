import time
import re
from typing import List, Set
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from scrapers.base import BaseScraper, Job
from storage.seen_store import load_seen_ids, save_seen_ids

MICROSOFT_EXPERIENCED_URL = (
    "https://jobs.careers.microsoft.com/global/en/search"
    "?lc=United%20States&p=Software%20Engineering"
    "&exp=Experienced%20professionals&rt=Individual%20Contributor"
    "&et=Full-Time&l=en_us&pg=1&pgSz=20&o=Recent&flt=true"
)

MICROSOFT_NEWGRAD_URL = (
    "https://jobs.careers.microsoft.com/global/en/search"
    "?lc=United%20States&p=Software%20Engineering"
    "&exp=Students%20and%20graduates&rt=Individual%20Contributor"
    "&et=Full-Time&l=en_us&pg=1&pgSz=20&o=Recent&flt=true"
)

def slugify_title(title: str) -> str:
    return re.sub(r"\s+", "-", title.strip())

class MicrosoftScraper(BaseScraper):
    def __init__(self, name: str, url: str, seen_file: str):
        super().__init__(name, url, seen_file)

    def _load_seen(self) -> Set[str]:
        return load_seen_ids(self.seen_file)

    def _save_seen(self, seen: Set[str]) -> None:
        save_seen_ids(self.seen_file, seen)

    def scrape(self, driver: WebDriver) -> List[Job]:
        seen_ids = self._load_seen()
        new_jobs: List[Job] = []

        driver.get(self.url)
        time.sleep(30)  # adjust if you want to replace with WebDriverWait

        job_cards = driver.find_elements(By.CSS_SELECTOR, "div[aria-label^='Job item']")

        for card in job_cards:
            try:
                # Only jobs posted "Today"
                try:
                    card.find_element(By.XPATH, ".//span[contains(text(), 'Today')]")
                except Exception:
                    continue

                title_elem = card.find_element(By.TAG_NAME, "h2")
                title = title_elem.text.strip()

                aria_label = card.get_attribute("aria-label") or ""
                job_id = aria_label.split(" ")[-1]

                try:
                    location_elem = card.find_element(
                        By.XPATH,
                        ".//i[@data-icon-name='POI']/following-sibling::span",
                    )
                    location = location_elem.text.strip()
                except Exception:
                    location = "Unknown"

                slug = slugify_title(title)
                job_url = f"https://jobs.careers.microsoft.com/global/en/job/{job_id}/{slug}"

                if job_id not in seen_ids:
                    job = Job(
                        job_id=job_id,
                        title=title,
                        location=location,
                        url=job_url,
                        source=self.name,
                    )
                    new_jobs.append(job)
                    seen_ids.add(job_id)
            except Exception as e:
                print(f"❌ Error parsing Microsoft card: {e}")
                continue

        self._save_seen(seen_ids)
        return new_jobs

def make_microsoft_scrapers(get_seen_file):
    return [
        MicrosoftScraper(
            name="Microsoft Experienced",
            url=MICROSOFT_EXPERIENCED_URL,
            seen_file=get_seen_file("microsoft_experienced"),
        ),
        MicrosoftScraper(
            name="Microsoft New Grad",
            url=MICROSOFT_NEWGRAD_URL,
            seen_file=get_seen_file("microsoft_newgrad"),
        ),
    ]
