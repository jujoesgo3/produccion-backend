from pydantic import BaseModel
from datetime import datetime
from typing import Dict

class IngestRequest(BaseModel):
    plant_id: str
    line_id: str
    timestamp: datetime
    counts: Dict[str, int]
