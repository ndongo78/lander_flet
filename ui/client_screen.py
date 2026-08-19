from uuid import uuid4

from flet import (
    Page,
    TextField,
    ListView,
    Row,
    Text,
    IconButton,
    Icons,
    Colors,
    Button,
    SafeArea,
    Container,
    Column,
    CrossAxisAlignment,
    padding,
)

from models.client import Client
from services.client_service import ClientService


def client_screen(
    page: Page,
    client_service: ClientService,
):
    is_update = False
    selected_client: Client | None = None

    name = TextField(label="Nom")
    phone = TextField(label="Téléphone")

    client_list = ListView(
        spacing=10,
    )

    def refresh_clients():
        client_list.controls.clear()

        for client in client_service.clients:
            client_list.controls.append(
                Row(
                    controls=[
                        Text(client.name),
                        Text(client.phone),

                        IconButton(
                            icon=Icons.EDIT,
                            icon_color=Colors.BLUE,
                            on_click=lambda e, c=client: edit_client(c),
                        ),

                        IconButton(
                            icon=Icons.DELETE,
                            icon_color=Colors.RED,
                            on_click=lambda e, c=client: delete_client(c.id),
                        ),
                    ]
                )
            )

    def add_client(e):
        new_client = Client(
            id=uuid4(),
            name=name.value,
            phone=phone.value,
        )

        client_service.add_client(new_client)

        name.value = ""
        phone.value = ""

        refresh_clients()
        page.update()

    def edit_client(client: Client):
        nonlocal is_update, selected_client

        selected_client = client
        is_update = True

        name.value = client.name
        phone.value = client.phone

        submit_button.content = "Modifier client"

        page.update()

    def handle_edit(e):
        nonlocal is_update, selected_client

        if selected_client is None:
            return

        updated_client = Client(
            id=selected_client.id,
            name=name.value,
            phone=phone.value,
        )

        client_service.update_client(
            selected_client.id,
            updated_client,
        )

        selected_client = None
        is_update = False

        name.value = ""
        phone.value = ""

        submit_button.content = "Ajouter client"

        refresh_clients()
        page.update()

    def delete_client(client_id):
        client_service.delete_client(client_id)

        refresh_clients()
        page.update()

    def submit_client(e):
        if is_update:
            handle_edit(e)
        else:
            add_client(e)

    submit_button = Button(
        content="Ajouter client",
        on_click=submit_client,
    )

    refresh_clients()

    return SafeArea(
        content=Container(
            padding=padding.Padding.all(20),
            expand=True,
            content=Column(
                horizontal_alignment=CrossAxisAlignment.CENTER,
                controls=[
                    Text("Mes clients", size=30),
                    name,
                    phone,
                    submit_button,
                    client_list,
                ],
            ),
        )
    )