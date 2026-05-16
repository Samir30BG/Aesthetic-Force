import flet as ft

from components.layout import base_layout


def ejercicios_home_view(
    page,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # -----------------------------
    # RUTINAS PREDEFINIDAS
    # -----------------------------
    rutinas = [
        {
            "nombre": "Push Pull Legs",
            "descripcion": "Rutina clásica de hipertrofia"
        },

        {
            "nombre": "Upper Lower",
            "descripcion": "División tren superior e inferior"
        },

        {
            "nombre": "Arnold Split",
            "descripcion": "Rutina avanzada estilo Arnold"
        }
    ]

    # -----------------------------
    # CARD RUTINA
    # -----------------------------
    def rutina_card(nombre, descripcion):

        return ft.Container(
            width=350,
            padding=20,
            border_radius=20,
            border=ft.border.all(
                1,
                PRIMARY_COLOR
            ),

            ink=True,

            on_click=lambda e: page.go(
                f"/ejercicios/grupos/{nombre}"
            ),

            content=ft.Column(
                spacing=8,
                controls=[

                    ft.Row(
                        controls=[

                            ft.Icon(
                                ft.Icons.FITNESS_CENTER,
                                color=PRIMARY_COLOR,
                                size=28
                            ),

                            ft.Text(
                                nombre,
                                size=22,
                                weight="bold"
                            ),
                        ]
                    ),

                    ft.Text(
                        descripcion,
                        size=14,
                        color="white70"
                    )
                ]
            )
        )

    # -----------------------------
    # BOTÓN NUEVA RUTINA
    # -----------------------------
    nueva_rutina_btn = ft.Container(
        width=350,
        padding=20,
        border_radius=20,

        bgcolor=PRIMARY_COLOR,

        ink=True,

        on_click=lambda e: page.go(
            "/ejercicios/crear"
        ),

        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[

                ft.Icon(
                    ft.Icons.ADD,
                    color="black"
                ),

                ft.Text(
                    "Crear rutina personalizada",
                    color="black",
                    weight="bold",
                    size=16
                )
            ]
        )
    )

    # -----------------------------
    # CONTENIDO
    # -----------------------------
    content = ft.Container(
        width=400,
        padding=20,

        content=ft.Column(
            scroll=ft.ScrollMode.AUTO,
            spacing=25,

            horizontal_alignment=ft.CrossAxisAlignment.CENTER,

            controls=[

                # -----------------------------
                # HEADER
                # -----------------------------
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,

                    controls=[

                        ft.Icon(
                            ft.Icons.FITNESS_CENTER,
                            size=60,
                            color=PRIMARY_COLOR
                        ),

                        ft.Text(
                            "Rutinas de entrenamiento",
                            size=30,
                            weight="bold"
                        ),

                        ft.Text(
                            "Selecciona una rutina o crea la tuya",
                            color="white70",
                            text_align=ft.TextAlign.CENTER
                        ),
                    ]
                ),

                # -----------------------------
                # RUTINAS
                # -----------------------------
                *[
                    rutina_card(
                        rutina["nombre"],
                        rutina["descripcion"]
                    )
                    for rutina in rutinas
                ],

                # -----------------------------
                # NUEVA RUTINA
                # -----------------------------
                nueva_rutina_btn,

                # -----------------------------
                # BOTÓN VOLVER
                # -----------------------------
                ft.TextButton(
                    "Volver al dashboard",
                    on_click=lambda _: page.go(
                        "/dashboard"
                    )
                ),

                ft.Container(height=40),
            ]
        )
    )

    # -----------------------------
    # VIEW
    # -----------------------------
    return ft.View(
        route="/ejercicios",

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