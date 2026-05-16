import flet as ft

from components.layout import base_layout


def rutina_detalle_view(
    page,
    rutina_nombre,
    rutina_manager,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # ---------------------------------
    # OBTENER RUTINA
    # ---------------------------------
    rutina = rutina_manager.obtener_rutina(
        rutina_nombre
    )

    if not rutina:

        return ft.View(
            route="/ejercicios",
            controls=[
                ft.Text("Rutina no encontrada")
            ]
        )

    dias = rutina["dias"]

    # ---------------------------------
    # CONTENEDOR DÍAS
    # ---------------------------------
    lista_dias = ft.Column(
        spacing=20
    )

    # ---------------------------------
    # ELIMINAR EJERCICIO
    # ---------------------------------
    def eliminar_ejercicio(
        dia_nombre,
        ejercicio
    ):

        rutina_manager.eliminar_ejercicio(
            rutina_nombre,
            dia_nombre,
            ejercicio
        )

        actualizar_ui()

    # ---------------------------------
    # ACTUALIZAR UI
    # ---------------------------------
    def actualizar_ui():

        lista_dias.controls.clear()

        for dia in dias:

            ejercicios = dia["ejercicios"]

            ejercicios_column = ft.Column(
                spacing=10
            )

            # ---------------------------------
            # SIN EJERCICIOS
            # ---------------------------------
            if len(ejercicios) == 0:

                ejercicios_column.controls.append(

                    ft.Container(
                        padding=15,

                        border_radius=15,

                        border=ft.border.all(
                            1,
                            PRIMARY_COLOR
                        ),

                        content=ft.Text(
                            "No hay ejercicios",
                            color="white70"
                        )
                    )
                )

            # ---------------------------------
            # LISTA EJERCICIOS
            # ---------------------------------
            else:

                for ejercicio in ejercicios:

                    ejercicios_column.controls.append(

                        ft.Container(
                            padding=15,

                            border_radius=15,

                            border=ft.border.all(
                                1,
                                PRIMARY_COLOR
                            ),

                            content=ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

                                controls=[

                                    ft.Text(
                                        ejercicio,
                                        size=16,
                                        weight="bold"
                                    ),

                                    ft.IconButton(
                                        icon=ft.Icons.DELETE,
                                        icon_color="red",

                                        on_click=lambda e,
                                        d=dia["nombre"],
                                        ex=ejercicio:
                                        eliminar_ejercicio(
                                            d,
                                            ex
                                        )
                                    )
                                ]
                            )
                        )
                    )

            # ---------------------------------
            # CARD DÍA
            # ---------------------------------
            lista_dias.controls.append(

                ft.Container(
                    width=370,
                    padding=20,

                    border_radius=20,

                    border=ft.border.all(
                        2,
                        PRIMARY_COLOR
                    ),

                    content=ft.Column(
                        spacing=15,

                        controls=[

                            # HEADER DÍA
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,

                                controls=[

                                    ft.Text(
                                        dia["nombre"],
                                        size=22,
                                        weight="bold"
                                    ),

                                    ft.FilledButton(
                                        "Agregar",

                                        style=ft.ButtonStyle(
                                            bgcolor=PRIMARY_COLOR,
                                            color="black"
                                        ),

                                        on_click=lambda _,
                                        nombre_dia=dia["nombre"]:
                                        page.go(
                                            f"/ejercicios/grupos/"
                                            f"{rutina_nombre}/"
                                            f"{nombre_dia}"
                                        )
                                    )
                                ]
                            ),

                            ejercicios_column
                        ]
                    )
                )
            )

        page.update()

    # ---------------------------------
    # CARGA INICIAL
    # ---------------------------------
    actualizar_ui()

    # ---------------------------------
    # CONTENIDO
    # ---------------------------------
    content = ft.Container(
        width=400,
        padding=20,

        content=ft.Column(
            spacing=20,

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
                            rutina_nombre,
                            size=32,
                            weight="bold"
                        ),

                        ft.Text(
                            f"{len(dias)} días",
                            color="white70"
                        )
                    ]
                ),

                # ---------------------------------
                # BOTONES
                # ---------------------------------
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=15,

                    controls=[

                        ft.OutlinedButton(
                            "Dashboard",

                            on_click=lambda _:
                            page.go("/dashboard")
                        ),

                        ft.OutlinedButton(
                            "Rutinas",

                            on_click=lambda _:
                            page.go("/ejercicios")
                        )
                    ]
                ),

                # ---------------------------------
                # DÍAS
                # ---------------------------------
                lista_dias,

                ft.Container(height=40)
            ]
        )
    )

    # ---------------------------------
    # VIEW
    # ---------------------------------
    return ft.View(
        route=f"/ejercicios/rutina/{rutina_nombre}",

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