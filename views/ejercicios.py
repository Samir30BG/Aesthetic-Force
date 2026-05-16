import flet as ft

from components.layout import base_layout


def ejercicios_view(
    page,
    current_user,
    rutina_manager,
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
            route="/ejercicios",
            controls=[
                ft.Text("No hay usuario activo")
            ]
        )

    # -----------------------------
    # OBTENER RUTINAS
    # -----------------------------
    rutinas = rutina_manager.obtener_rutinas()

    # -----------------------------
    # INPUT NUEVA RUTINA
    # -----------------------------
    nueva_rutina = ft.TextField(
        label="Nueva rutina",
        width=350,

        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,

        label_style=ft.TextStyle(
            color=PRIMARY_COLOR
        ),

        cursor_color=PRIMARY_COLOR
    )

    mensaje = ft.Text()

    # -----------------------------
    # CREAR RUTINA
    # -----------------------------
    def crear_rutina(e):

        nombre = (
            nueva_rutina.value.strip()
            if nueva_rutina.value
            else ""
        )

        if nombre == "":

            mensaje.color = "red"

            mensaje.value = (
                "Escribe un nombre para la rutina"
            )

            page.update()

            return

        # -----------------------------
        # CREAR
        # -----------------------------
        rutina_manager.crear_rutina(
            nombre
        )

        mensaje.color = "green"

        mensaje.value = (
            "Rutina creada correctamente"
        )

        page.update()

        # -----------------------------
        # ABRIR RUTINA
        # -----------------------------
        page.go(
            f"/ejercicios/rutina/{nombre}"
        )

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

            content=ft.Column(
                spacing=15,

                controls=[

                    # -----------------------------
                    # HEADER
                    # -----------------------------
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

                        controls=[

                            ft.Row(
                                spacing=15,

                                controls=[

                                    ft.Icon(
                                        ft.Icons.FITNESS_CENTER,
                                        color=PRIMARY_COLOR,
                                        size=35
                                    ),

                                    ft.Column(
                                        spacing=2,

                                        controls=[

                                            ft.Text(
                                                nombre,
                                                size=22,
                                                weight="bold"
                                            ),

                                            ft.Text(
                                                descripcion,
                                                color="white70",
                                                size=13
                                            )
                                        ]
                                    )
                                ]
                            )
                        ]
                    ),

                    # -----------------------------
                    # BOTONES
                    # -----------------------------
                    ft.Row(
                        spacing=15,

                        controls=[

                            ft.FilledButton(
                                "Abrir",

                                width=140,

                                style=ft.ButtonStyle(
                                    bgcolor=PRIMARY_COLOR,
                                    color="black"
                                ),

                                on_click=lambda _:
                                page.go(
                                    f"/ejercicios/rutina/{nombre}"
                                )
                            ),

                            ft.OutlinedButton(
                                "Agregar",

                                width=140,

                                on_click=lambda _:
                                page.go(
                                    f"/ejercicios/rutina/{nombre}"
                                )
                            )
                        ]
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
                            ft.Icons.FITNESS_CENTER,
                            size=70,
                            color=PRIMARY_COLOR
                        ),

                        ft.Text(
                            "Rutinas de entrenamiento",
                            size=30,
                            weight="bold",
                            text_align=ft.TextAlign.CENTER
                        ),

                        ft.Text(
                            (
                                "Crea y personaliza "
                                "tus rutinas semanales"
                            ),

                            color="white70",
                            text_align=ft.TextAlign.CENTER
                        )
                    ]
                ),

                # -----------------------------
                # CREAR RUTINA
                # -----------------------------
                ft.Container(
                    width=350,
                    padding=20,

                    border_radius=20,

                    border=ft.border.all(
                        1,
                        PRIMARY_COLOR
                    ),

                    content=ft.Column(
                        spacing=15,

                        controls=[

                            ft.Text(
                                "Crear nueva rutina",
                                size=20,
                                weight="bold"
                            ),

                            nueva_rutina,

                            ft.FilledButton(
                                "Crear rutina",

                                width=350,

                                style=ft.ButtonStyle(
                                    bgcolor=PRIMARY_COLOR,
                                    color="black"
                                ),

                                on_click=crear_rutina
                            ),

                            mensaje
                        ]
                    )
                ),

                # -----------------------------
                # RUTINAS PREDETERMINADAS
                # -----------------------------
                ft.Column(
                    spacing=20,

                    controls=[

                        ft.Text(
                            "Rutinas predeterminadas",
                            size=24,
                            weight="bold"
                        ),

                        rutina_card(
                            "Push Pull Legs",
                            (
                                "División clásica "
                                "de empuje, jalón y pierna"
                            )
                        ),

                        rutina_card(
                            "Arnold Split",
                            (
                                "Rutina estilo Arnold "
                                "con alto volumen"
                            )
                        ),

                        rutina_card(
                            "Upper Lower",
                            (
                                "División tren superior "
                                "y tren inferior"
                            )
                        ),
                    ]
                ),

                # -----------------------------
                # RUTINAS PERSONALIZADAS
                # -----------------------------
                ft.Column(
                    spacing=20,

                    controls=[

                        ft.Text(
                            "Tus rutinas",
                            size=24,
                            weight="bold"
                        ),

                        *[
                            rutina_card(
                                rutina,
                                "Rutina personalizada"
                            )

                            for rutina in rutinas

                            if rutina not in [
                                "Push Pull Legs",
                                "Arnold Split",
                                "Upper Lower"
                            ]
                        ]
                    ]
                ),

                # -----------------------------
                # FOOTER
                # -----------------------------
                ft.TextButton(
                    "Volver",

                    on_click=lambda _:
                    page.go("/dashboard")
                ),

                ft.Container(height=40)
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