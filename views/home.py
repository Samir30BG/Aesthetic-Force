import flet as ft

def home_view(page, sphere, top_bar, PRIMARY_COLOR, BACKGROUND_DARK, BACKGROUND_LIGHT, current_user):

    return ft.View(
        route="/",
        controls=[
            ft.Stack(
                expand=True,
                controls=[

                    # 🔥 FONDO
                    ft.Container(
                        expand=True,
                        bgcolor=(
                            BACKGROUND_DARK
                            if page.theme_mode == ft.ThemeMode.DARK
                            else BACKGROUND_LIGHT
                        )
                    ),

                    # 🔥 ESFERA
                    ft.Container(
                        expand=True,
                        alignment=ft.Alignment(0, 0),
                        content=sphere,
                    ),

                    # 🔥 UI
                    ft.Column(
                        expand=True,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[

                            # 🔝 TOP BAR BIEN POSICIONADO
                            ft.Row(
                                alignment=ft.MainAxisAlignment.END,
                                controls=[
                                    top_bar()
                                ]
                            ),

                            ft.Container(expand=True),

                            # 🔥 BOTONES
                            *(
                                [
                                    ft.FilledButton(
                                        content=ft.Text("Registrarse", color="black"),
                                        style=ft.ButtonStyle(bgcolor=PRIMARY_COLOR),
                                        on_click=lambda _: page.go("/register"),
                                    ),

                                    ft.OutlinedButton(
                                        content=ft.Text("Iniciar sesión"),
                                        on_click=lambda _: page.go("/login"),
                                    ),
                                ]
                                if current_user is None
                                else
                                [
                                    ft.FilledButton(
                                        content=ft.Text("Perfil"),
                                        style=ft.ButtonStyle(bgcolor=PRIMARY_COLOR),
                                        on_click=lambda _: page.go("/profile"),
                                    ),

                                    ft.FilledButton(
                                        "Dashboard",
                                        style=ft.ButtonStyle(bgcolor=PRIMARY_COLOR),
                                        on_click=lambda _: page.go("/dashboard"),
                                    ),

                                    ft.OutlinedButton(
                                        content=ft.Text("Cerrar sesión"),
                                        on_click=lambda _: page.go("/logout"),
                                    ),
                                ]
                            ),

                            ft.Container(height=40),
                        ],
                    ),
                ],
            )
        ],
    )