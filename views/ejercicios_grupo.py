import flet as ft

from components.layout import base_layout


def ejercicios_grupo_view(
    page,
    rutina_nombre,
    dia_nombre,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # -----------------------------
    # GRUPOS MUSCULARES
    # -----------------------------
    grupos = [

        {
            "nombre": "Pecho",
            "icono": ft.Icons.FITNESS_CENTER
        },

        {
            "nombre": "Espalda",
            "icono": ft.Icons.ACCESSIBILITY_NEW
        },

        {
            "nombre": "Pierna",
            "icono": ft.Icons.DIRECTIONS_RUN
        },

        {
            "nombre": "Hombro",
            "icono": ft.Icons.SPORTS_GYMNASTICS
        },

        {
            "nombre": "Bíceps",
            "icono": ft.Icons.SPORTS
        },

        {
            "nombre": "Tríceps",
            "icono": ft.Icons.FRONT_HAND
        },

        {
            "nombre": "Abdomen",
            "icono": ft.Icons.SELF_IMPROVEMENT
        },

        {
            "nombre": "Cardio",
            "icono": ft.Icons.FAVORITE
        }
    ]

    # -----------------------------
    # GRID
    # -----------------------------
    grid = ft.Column(
        spacing=20
    )

    # -----------------------------
    # CREAR CARDS
    # -----------------------------
    for grupo in grupos:

        grid.controls.append(

            ft.Container(
                width=360,
                padding=20,

                border_radius=25,

                border=ft.border.all(
                    1,
                    PRIMARY_COLOR
                ),

                content=ft.Column(
                    spacing=20,

                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,

                    controls=[

                        # -----------------------------
                        # ICONO
                        # -----------------------------
                        ft.Icon(
                            grupo["icono"],
                            size=55,
                            color=PRIMARY_COLOR
                        ),

                        # -----------------------------
                        # NOMBRE
                        # -----------------------------
                        ft.Text(
                            grupo["nombre"],
                            size=24,
                            weight="bold"
                        ),

                        # -----------------------------
                        # BOTÓN
                        # -----------------------------
                        ft.FilledButton(
                            "Seleccionar",

                            width=250,

                            style=ft.ButtonStyle(
                                bgcolor=PRIMARY_COLOR,
                                color="black"
                            ),

                            on_click=lambda _,
                            g=grupo["nombre"]:
                            page.go(
                                f"/ejercicios/selector/"
                                f"{rutina_nombre}/"
                                f"{dia_nombre}/"
                                f"{g}"
                            )
                        )
                    ]
                )
            )
        )

    # -----------------------------
    # CONTENIDO
    # -----------------------------
    content = ft.Container(
        width=400,
        padding=20,

        content=ft.Column(
            spacing=25,

            scroll=ft.ScrollMode.AUTO,

            horizontal_alignment=ft.CrossAxisAlignment.CENTER,

            controls=[

                # -----------------------------
                # HEADER
                # -----------------------------
                ft.Column(
                    spacing=10,

                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,

                    controls=[

                        ft.Icon(
                            ft.Icons.FOLDER_SPECIAL,
                            size=70,
                            color=PRIMARY_COLOR
                        ),

                        ft.Text(
                            "Selecciona un grupo muscular",
                            size=28,
                            weight="bold",
                            text_align=ft.TextAlign.CENTER
                        ),

                        ft.Text(
                            rutina_nombre,
                            color="white70"
                        ),

                        ft.Text(
                            dia_nombre,
                            color=PRIMARY_COLOR,
                            size=16,
                            weight="bold"
                        )
                    ]
                ),

                # -----------------------------
                # LISTA
                # -----------------------------
                grid,

                # -----------------------------
                # VOLVER
                # -----------------------------
                ft.TextButton(
                    "Volver",

                    on_click=lambda _: page.go(
                        f"/ejercicios/rutina/{rutina_nombre}"
                    )
                ),

                ft.Container(height=40)
            ]
        )
    )

    # -----------------------------
    # VIEW
    # -----------------------------
    return ft.View(
        route=(
            f"/ejercicios/grupos/"
            f"{rutina_nombre}/"
            f"{dia_nombre}"
        ),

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