# Demo adapter B — simulates slower results
import time, random
from .base import BaseAdapter

class SourceBAdapter(BaseAdapter):
    name = "source_b"

    def search(self, keyword: str, location: str):
        for i in range(15):
            if self._stop:
                break
            yield {
                "source": self.name,
                "name": f"{keyword.title()} & Partners {i+1}",
                "website": None,
                "email": "info@example.org",
                "phone": None,
                "address": f"{location or 'Metro'}",
                "category": "Services",
            }
            time.sleep(random.uniform(0.12, 0.25))
