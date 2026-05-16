import flet as ft

from components.layout import base_layout


def profile_view(
    page,
    current_user,
    usuarios,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # -----------------------------
    # VALIDACIÓN
    # -----------------------------
    if not current_user:

        return ft.View(
            route="/profile",
            controls=[
                ft.Text("No hay usuario activo")
            ]
        )

    # -----------------------------
    # UI
    # -----------------------------
    content = ft.Container(
        width=400,
        padding=20,

        content=ft.Column(
            spacing=20,
            scroll=ft.ScrollMode.AUTO,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,

            controls=[

                ft.Text(
                    "Perfil",
                    size=30,
                    weight="bold"
                ),

                ft.Container(
                    width=350,
                    padding=20,
                    border=ft.border.all(
                        2,
                        PRIMARY_COLOR
                    ),
                    border_radius=20,

                    content=ft.Column(
                        spacing=10,
                        controls=[

                            ft.Text(
                                f"👤 Nombre: {current_user['nombre']}",
                                size=18
                            ),

                            ft.Text(
                                f"🎂 Edad: {current_user['edad']}"
                            ),

                            ft.Text(
                                f"📏 Altura: {current_user['altura']} cm"
                            ),

                            ft.Text(
                                f"⚖️ Peso: {current_user['peso']} kg"
                            ),

                            ft.Text(
                                f"🧬 Género: {current_user['genero']}"
                            ),

                            ft.Text(
                                f"🎯 Objetivo: {current_user['objetivo']}"
                            ),
                        ]
                    )
                ),

                ft.FilledButton(
                    "Ir al Dashboard",
                    width=350,
                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_COLOR,
                        color="black"
                    ),
                    on_click=lambda _: page.go("/dashboard")
                ),

                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[

                        ft.OutlinedButton(
                            "Dashboard",
                            on_click=lambda _: page.go("/dashboard")
                        ),

                        ft.OutlinedButton(
                            "Nutrición",
                            on_click=lambda _: page.go("/nutricion")
                        ),

                        ft.OutlinedButton(
                            "Ejercicios",
                            on_click=lambda _: page.go("/ejercicios")
                        ),

                        ft.FilledButton(
                            "IA",
                            bgcolor=PRIMARY_COLOR,
                            color="black",
                            on_click=lambda _: page.go("/ia")
                        ),
                    ]
                ),

                ft.Container(height=50),
            ]
        )
    )

    return ft.View(
        route="/profile",
        scroll=ft.ScrollMode.AUTO,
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