import flet as ft

from components.layout import base_layout


def visualizer_view(
    page,
    top_bar,
    bg_dark,
    bg_light
):

    web = ft.WebView(
        url="/visualizer.html",

        expand=True
    )

    content = ft.Container(
        expand=True,

        padding=0,

        content=web
    )

    return ft.View(
        route="/visualizer",

        controls=[

            base_layout(
                page,
                content,
                top_bar,
                bg_dark,
                bg_light
            )
        ]
    )