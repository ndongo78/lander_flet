from dataclasses import dataclass
from landscape_manager.models.service import Service



@dataclass
class Service:
  services: list(Service) = field(default_factory=list)
  
  def create_service(self,new_service: Service)->bool:
    
    for service in self.services:
      if(service.name == new_service.name):
        print("exist service")
        return False
    
    self.append(new_service)
    return True