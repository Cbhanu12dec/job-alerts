from dataclasses import dataclass
from abc import ABC, abstractmethod
from typing import List
from selenium.webdriver.remote.webdriver import WebDriver

@dataclass
class Job:
    job_id: str
    title: str
    location: str
    url: str
    source: str  # e.g. "Microsoft Experienced"

class BaseScraper(ABC):
    def __init__(self, name: str, url: str, seen_file: str):
        self.name = name
        self.url = url
        self.seen_file = seen_file

    @abstractmethod
    def scrape(self, driver: WebDriver) -> List[Job]:
        """Return list of NEW jobs not previously seen."""
        ...
