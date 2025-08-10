# Demo adapter A — yields dummy items to show the flow
import time, random
from .base import BaseAdapter

class SourceAAdapter(BaseAdapter):
    name = "source_a"

    def search(self, keyword: str, location: str):
        for i in range(25):
            if self._stop:
                break
            yield {
                "source": self.name,
                "name": f"{keyword.title()} Co. {i+1}",
                "website": "https://example.com",
                "email": None,
                "phone": "+31 20 000 000",
                "address": f"{location or 'City'}",
                "category": "Business",
            }
            time.sleep(random.uniform(0.05, 0.15))
