import flet as ft

def base_layout(page, content, top_bar, bg_dark, bg_light):

    return ft.Stack(
        expand=True,
        controls=[

            # 🔥 FONDO
            ft.Container(
                expand=True,
                bgcolor=(
                    bg_dark
                    if page.theme_mode == ft.ThemeMode.DARK
                    else bg_light
                )
            ),

            # 🔥 CONTENIDO
            ft.Column(
                expand=True,
                controls=[
                    top_bar(),

                    # 🔥 CONTENIDO CON SCROLL + CENTRADO REAL
                    ft.Container(
                        expand=True,
                        alignment=ft.Alignment(0, -1),  # 👈 clave
                        content=ft.Container(
                            width=400,
                            content=content
                        )
                    ),
                ],
            )
        ]
    )