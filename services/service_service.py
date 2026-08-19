from dataclasses import dataclass, field
from typing import List
from models.service import Service


@dataclass
class ServiceService:
    services: List[Service] = field(default_factory=list)

    def create_service(self, new_service: Service) -> bool:
        for service in self.services:
            if service.name == new_service.name:
                print("exist service")
                return False

        self.services.append(new_service)
        return True