from flet import (
    AppBar,
    Colors,
    Icon,
    IconButton,
    Icons,
    PaddingValue,
    TextStyle,
    VerticalDivider,
)

def root_appBar(handle_show_drawer):
    
    return AppBar(
        title= "Gestionnaire de paysage",
        bgcolor= Colors.GREEN_700,
        title_text_style= TextStyle(
            color= Colors.WHITE,
            size=24,
            italic= True,
            ),
        center_title= True,
        leading= IconButton(
            icon=Icons.MENU,
            icon_size= 28,
            icon_color=Colors.WHITE,
            on_click= handle_show_drawer,
        ),
        actions_padding= 10,
        actions=[
            IconButton(
                icon=Icons.SEARCH,
                icon_size= 28,
                icon_color=Colors.WHITE,
            ),
            IconButton(
                icon=Icons.NOTIFICATIONS,
                icon_color=Colors.WHITE,
            ),
        ]
    )