import flet as ft

from components.layout import base_layout


def admin_dashboard_view(
    page,
    current_user,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # ---------------------------------
    # CARD BUILDER
    # ---------------------------------
    def admin_card(
        titulo,
        descripcion,
        icono,
        ruta
    ):

        return ft.Container(
            width=350,
            padding=20,

            border_radius=20,

            border=ft.border.all(
                1,
                PRIMARY_COLOR
            ),

            ink=True,

            on_click=lambda _: page.go(ruta),

            content=ft.Column(
                spacing=15,

                horizontal_alignment=ft.CrossAxisAlignment.CENTER,

                controls=[

                    ft.Icon(
                        icono,
                        size=60,
                        color=PRIMARY_COLOR
                    ),

                    ft.Text(
                        titulo,
                        size=24,
                        weight="bold",
                        text_align=ft.TextAlign.CENTER
                    ),

                    ft.Text(
                        descripcion,
                        size=14,
                        color="white70",
                        text_align=ft.TextAlign.CENTER
                    )
                ]
            )
        )

    # ---------------------------------
    # CONTENT
    # ---------------------------------
    content = ft.Container(
        width=400,
        padding=20,

        content=ft.Column(
            spacing=25,

            scroll=ft.ScrollMode.AUTO,

            horizontal_alignment=ft.CrossAxisAlignment.CENTER,

            controls=[

                # ---------------------------------
                # HEADER
                # ---------------------------------
                ft.Column(
                    spacing=10,

                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,

                    controls=[

                        ft.Icon(
                            ft.Icons.ADMIN_PANEL_SETTINGS,
                            size=80,
                            color=PRIMARY_COLOR
                        ),

                        ft.Text(
                            "Panel Administrativo",
                            size=32,
                            weight="bold",
                            text_align=ft.TextAlign.CENTER
                        ),

                        ft.Text(
                            f"Administrador: {current_user['nombre']}",
                            size=16,
                            color="white70"
                        )
                    ]
                ),

                # ---------------------------------
                # USERS CRUD
                # ---------------------------------
                admin_card(
                    "CRUD Usuarios",
                    (
                        "Crear, visualizar y eliminar "
                        "usuarios del sistema."
                    ),
                    ft.Icons.GROUP,
                    "/admin/users"
                ),

                # ---------------------------------
                # RUTINAS CRUD
                # ---------------------------------
                admin_card(
                    "CRUD Rutinas",
                    (
                        "Gestionar rutinas y ejercicios "
                        "del sistema fitness."
                    ),
                    ft.Icons.FITNESS_CENTER,
                    "/admin/rutinas"
                ),

                # ---------------------------------
                # NUTRICIÓN CRUD
                # ---------------------------------
                admin_card(
                    "CRUD Nutrición",
                    (
                        "Administrar comidas, calorías "
                        "y planes nutricionales."
                    ),
                    ft.Icons.RESTAURANT,
                    "/admin/nutricion"
                ),

                # ---------------------------------
                # FOOTER
                # ---------------------------------
                ft.TextButton(
                    "Cerrar sesión",

                    on_click=lambda _:
                    page.go("/logout")
                ),

                ft.Container(height=40)
            ]
        )
    )

    # ---------------------------------
    # VIEW
    # ---------------------------------
    return ft.View(
        route="/admin",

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