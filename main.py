from landscape_manager.services.client_service import ClientService
from landscape_manager.models.client import Client
from random import uniform
from uuid import uuid4
import flet as ft


client_service = ClientService()


# def main(page: ft.Page):
#     page.title = "Landscape Manager"

#     name = ft.TextField(label="Nom")
#     phone = ft.TextField(label="Téléphone")

#     # clients = ft.Column()

#     # def refresh_clients():
#     #     clients.controls.clear()

#     #     for client in client_service.clients:
#     #         clients.controls.append(
#     #             ft.Text(f"{client.name} - {client.phone}"),
#     #             ft.IconButton(icon= ft.Icons.EDIT, icon_color=ft.Colors.primary)
#     #         )

#     def add_client(e):
#         new_client = Client(
#             id=uniform(10, 999),
#             name=name.value,
#             phone=phone.value,
#         )

#         client_service.add_client(new_client)

#         # refresh_clients()

#         name.value = ""
#         phone.value = ""

#         page.update()

#     page.add(
#       ft.SafeArea(
#         content= ft.Column(
#           controls= [
#             ft.Text("Mes clients", size=30),
#         ft.ListView(
#           controls=[
#             ft.Row(
#               controls=[
#                 ft.Text(client.name),
#                 ft.Text(client.phone),
#                 ],
#               )
#               for client in client_service.clients
#             ],
#           ),
#           name,
#           phone,
#         ft.ElevatedButton(
#             "Ajouter client",
#             on_click=add_client,
#         ),
#             ]
#           )
#         )
        
        
#     )

def main(page: ft.Page):
    page.title = "Landscape Manager"
    n_name= ""
    n_phone= ""
    is_update= False
    selected_client = None
    
    name = ft.TextField(label="Nom")
    phone = ft.TextField(label="Téléphone")
    selected_client = None

    
    
    client_list = ft.ListView(
        spacing=10,
        
    )
    
    def refresh_clients():
        client_list.controls.clear()
        
        for client in client_service.clients:
            client_list.controls.append(
                ft.Row(
                    controls=[
                        ft.Text(client.name),
                        ft.Text(client.phone),
                        ft.IconButton(
                          icon= ft.Icons.EDIT,
                          icon_color= ft.Colors.BLUE,
                          on_click=lambda e,c=client:edit_client(client)
                          ),
                          ft.IconButton(
                            icon=ft.Icons.DELETE, icon_color= ft.Colors.RED
                            ),
                    
                    ]
                )
            )

    def handle_change(e):
      print(e)
      
    def add_client(e):
        refresh_clients()
        new_client = Client(
            id=uuid4(),
            name=name.value,
            phone=phone.value,
        )

        client_service.add_client(new_client)

        refresh_clients()

        name.value = ""
        phone.value = ""

        page.update()
    
    def edit_client(client: Client):
      nonlocal is_update, selected_client
      # print(f"id:  {client.id}")
      name.value= client.name
      phone.value= client.phone
      is_update= True
      selected_client= client
      submit_button.content="Update "
      # client.update_client(client.name,name.value)
      page.update()
      
    def handle_edit(e):
      print("client")
      nonlocal is_update, selected_client
      print(f" selected_client {selected_client}")
      new_up= Client(
        name= name,
        phone= phone,
        id= selected_client.id
        )
      client_service.update_client(selected_client.id,new_up)
      is_update= True
      selected_client= None
      submit_button.content= "Ajouter  client"
      page.update()
      
    def submit_client(e):
      if is_update:
        handle_edit(e)
      else:
        add_client(e)
        
    submit_button = ft.Button(
        content="Ajouter client",
        on_click= submit_client
    )  
      
    page.add(
        ft.SafeArea(
            content=ft.Column(
                controls=[
                  
                    ft.Text("Mes clients", size=30),
                    name,
                    # ft.TextField(
                    #   label="Nom",
                    #   on_change=handle_change
                    #   ),
                    phone,
                    submit_button,
                    # ft.ElevatedButton(
                    #   "Update client" if is_update else "Ajouter client",
                    #     on_click=add_client,
                    # ),
                    client_list,
                ]
            )
        )
    )

ft.run(
    main,
    view=ft.AppView.WEB_BROWSER,
    port=8550,
)