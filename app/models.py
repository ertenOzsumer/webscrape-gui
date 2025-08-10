from pydantic import BaseModel, Field
from typing import Optional

class ResultItem(BaseModel):
    """Represents a single business record scraped from a source."""
    source: str
    name: str
    website: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    category: Optional[str] = None
