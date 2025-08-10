# Base adapter definition
from typing import Iterable, Optional
from ..models import ResultItem

class BaseAdapter:
    name: str = "Base"
    _stop: bool = False

    def stop(self):
        """Request the adapter to stop gracefully."""
        self._stop = True

    def search(self, keyword: str, location: str) -> Iterable[dict]:
        """Yield dictionaries conforming to ResultItem model."""
        raise NotImplementedError
