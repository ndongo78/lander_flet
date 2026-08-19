
from services.client_service import ClientService
# from models.client import Client
# from random import uniform
# from uuid import uuid4, UUID
# import flet as ft

from flet import Page, run, AppView

from services.client_service import ClientService
from ui.root_drawer import root_drawer
from ui.app_bar_screen import root_appBar
from ui.client_screen import client_screen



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




client_service = ClientService()


def main(page: Page):
    page.title = "Landscape Manager"
    
    
    async def handle_show_drawer():
        await page.show_drawer()
        
    page.appbar= root_appBar(handle_show_drawer)
    page.drawer= root_drawer()
    
    page.add(
        client_screen(
            page=page,
            client_service=client_service,
        )
    )


run(
    main,
    view=AppView.WEB_BROWSER,
    port=8550,
)
