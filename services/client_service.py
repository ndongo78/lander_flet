from dataclasses import dataclass, field
from landscape_manager.models.client import Client
from uuid import UUID

@dataclass
class ClientService:
    clients: list[Client] = field(default_factory=list)

    def add_client(self, client: Client) -> bool:
        exist_client = any(
            existing_client.name == client.name
            for existing_client in self.clients
        )

        if exist_client:
            return False

        self.clients.append(client)
        return True
    
    def list_clients(self)->list[Client]:
      return self.clients
      
    def client_with(self,name)->Client:
      print(name)
      for client in self.clients:
        if client.name == name:
          return client
          
    def update_client(self,client_id: UUID,client:Client):
      
      for client in self.clients:
        if client.id == client_id:
          #client.name=new_name
          print("sel")
          return True
      # client= next(
      #   (client for client in self.clients if client.id == client_id),
      #   None
      #   )
      # print(client)
      
          
      print("Not found")  
      return False
      
    def delete_client(self,name):
      
      for client in self.clients:
        if client.name == name:
          self.clients.remove(client) 
          return True
         
      print("Not found 404")
      return False
      
         
        
        
         