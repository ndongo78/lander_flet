from flet import (
    Icons,
    NavigationDrawer,
    NavigationDrawerDestination,
)



def root_drawer():
    return NavigationDrawer(
        controls=[
            # Add your drawer content here
            NavigationDrawerDestination(
            icon=Icons.HOME_OUTLINED,
            label="Item 1",
        ),
            NavigationDrawerDestination(
            icon=Icons.HOME_OUTLINED,
            label="Item 1",
            )
        ]
    )
