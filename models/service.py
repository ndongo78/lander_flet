from dataclasses import dataclass
from datetime import datetime

@dataclass
class Service:
  id: int
  client_id: int
  name: str
  price: int
  created_at: datetime = datetime.now()