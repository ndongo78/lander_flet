from dataclasses  import dataclass
from random import uniform
from uuid import UUID

@dataclass
class Client:
  id: UUID
  name: str
  phone: str
  