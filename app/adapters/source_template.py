# Template for a new source adapter
# Fill in the scraping logic using requests/bs4 or Playwright.
import time, random
import requests
from bs4 import BeautifulSoup
from .base import BaseAdapter

class MySourceAdapter(BaseAdapter):
    name = "my_source"

    def search(self, keyword: str, location: str):
        # Example: build a query URL (respect site ToS/robots)
        # url = f"https://example.com/search?q={keyword}&loc={location}"
        # html = requests.get(url, timeout=20).text
        # soup = BeautifulSoup(html, "lxml")
        # for card in soup.select(".result"):
        #     if self._stop:
        #         break
        #     yield {
        #         "source": self.name,
        #         "name": card.select_one(".name").get_text(strip=True),
        #         "website": card.select_one("a.website")["href"],
        #         "email": None,
        #         "phone": None,
        #         "address": None,
        #         "category": None,
        #     }
        #     time.sleep(random.uniform(0.8, 1.6))
        yield from ()
