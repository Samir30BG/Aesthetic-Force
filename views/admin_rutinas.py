import flet as ft

from components.layout import base_layout


def admin_rutinas_view(
    page,
    rutina_manager,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # ---------------------------------
    # INPUTS
    # ---------------------------------
    nombre_rutina_input = ft.TextField(
        label="Nombre de rutina",
        width=320,

        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR
    )

    mensaje = ft.Text()

    # ---------------------------------
    # LISTA RUTINAS
    # ---------------------------------
    lista_rutinas = ft.Column(
        spacing=15
    )

    # ---------------------------------
    # ACTUALIZAR UI
    # ---------------------------------
    def actualizar_ui():

        lista_rutinas.controls.clear()

        rutinas = rutina_manager.obtener_rutinas()

        if len(rutinas) == 0:

            lista_rutinas.controls.append(

                ft.Text(
                    "No hay rutinas registradas"
                )
            )

        else:

            for nombre, rutina in rutinas.items():

                total_dias = len(
                    rutina["dias"]
                )

                total_ejercicios = 0

                for ejercicios in rutina["dias"].values():

                    total_ejercicios += len(
                        ejercicios
                    )

                lista_rutinas.controls.append(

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

                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

                                    controls=[

                                        ft.Text(
                                            nombre,
                                            size=22,
                                            weight="bold"
                                        ),

                                        ft.IconButton(
                                            icon=ft.Icons.DELETE,
                                            icon_color="red",

                                            on_click=lambda e,
                                            n=nombre:
                                            eliminar_rutina(n)
                                        )
                                    ]
                                ),

                                ft.Text(
                                    f"📅 Días: {total_dias}"
                                ),

                                ft.Text(
                                    f"🏋️ Ejercicios: {total_ejercicios}"
                                ),

                                ft.FilledButton(
                                    "Abrir rutina",

                                    style=ft.ButtonStyle(
                                        bgcolor=PRIMARY_COLOR,
                                        color="black"
                                    ),

                                    on_click=lambda _,
                                    n=nombre:
                                    page.go(
                                        f"/ejercicios/rutina/{n}"
                                    )
                                )
                            ]
                        )
                    )
                )

        page.update()

    # ---------------------------------
    # CREAR RUTINA
    # ---------------------------------
    def crear_rutina(e):

        nombre = nombre_rutina_input.value.strip()

        if nombre == "":

            mensaje.color = "red"

            mensaje.value = (
                "Debes escribir un nombre"
            )

            page.update()
            return

        rutina_manager.crear_rutina(
            nombre
        )

        mensaje.color = "green"

        mensaje.value = (
            "Rutina creada correctamente"
        )

        nombre_rutina_input.value = ""

        actualizar_ui()

    # ---------------------------------
    # ELIMINAR RUTINA
    # ---------------------------------
    def eliminar_rutina(nombre):

        rutinas = rutina_manager.obtener_rutinas()

        if nombre in rutinas:

            del rutinas[nombre]

        actualizar_ui()

    # ---------------------------------
    # INIT
    # ---------------------------------
    actualizar_ui()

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
                            ft.Icons.FITNESS_CENTER,
                            size=70,
                            color=PRIMARY_COLOR
                        ),

                        ft.Text(
                            "CRUD Rutinas",
                            size=30,
                            weight="bold"
                        )
                    ]
                ),

                # ---------------------------------
                # FORM
                # ---------------------------------
                nombre_rutina_input,

                ft.FilledButton(
                    "Crear rutina",
                    width=320,

                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_COLOR,
                        color="black"
                    ),

                    on_click=crear_rutina
                ),

                mensaje,

                # ---------------------------------
                # LISTA
                # ---------------------------------
                ft.Text(
                    "Rutinas registradas",
                    size=22,
                    weight="bold"
                ),

                lista_rutinas,

                # ---------------------------------
                # VOLVER
                # ---------------------------------
                ft.TextButton(
                    "Volver",

                    on_click=lambda _:
                    page.go("/admin")
                ),

                ft.Container(height=50)
            ]
        )
    )

    # ---------------------------------
    # VIEW
    # ---------------------------------
    return ft.View(
        route="/admin/rutinas",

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