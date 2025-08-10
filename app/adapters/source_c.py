# Demo adapter C — different cadence
import time, random
from .base import BaseAdapter

class SourceCAdapter(BaseAdapter):
    name = "source_c"

    def search(self, keyword: str, location: str):
        for i in range(10):
            if self._stop:
                break
            yield {
                "source": self.name,
                "name": f"{keyword.title()} Global {i+1}",
                "website": None,
                "email": None,
                "phone": None,
                "address": f"{location or 'Region'}",
                "category": "Manufacturing",
            }
            time.sleep(random.uniform(0.2, 0.35))
