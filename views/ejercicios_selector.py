import flet as ft

from components.layout import base_layout
from data.ejercicios_data import EJERCICIOS


def ejercicios_selector_view(
    page,
    rutina_nombre,
    dia_nombre,
    grupo_muscular,
    rutina_usuario,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # -----------------------------
    # EJERCICIOS DEL GRUPO
    # -----------------------------
    ejercicios = EJERCICIOS.get(
        grupo_muscular,
        []
    )

    # -----------------------------
    # CHECKBOXES
    # -----------------------------
    checkboxes = []

    # -----------------------------
    # MENSAJE
    # -----------------------------
    mensaje = ft.Text()

    # -----------------------------
    # BUSCADOR
    # -----------------------------
    buscador = ft.TextField(
        label="Buscar ejercicio",
        width=350,

        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,

        label_style=ft.TextStyle(
            color=PRIMARY_COLOR
        ),

        cursor_color=PRIMARY_COLOR
    )

    # -----------------------------
    # LISTA DINÁMICA
    # -----------------------------
    lista_ejercicios = ft.Column(
        spacing=10
    )

    # -----------------------------
    # ACTUALIZAR LISTA
    # -----------------------------
    def actualizar_lista():

        lista_ejercicios.controls.clear()

        checkboxes.clear()

        filtro = (
            buscador.value.lower()
            if buscador.value
            else ""
        )

        for ejercicio in ejercicios:

            if filtro in ejercicio.lower():

                checkbox = ft.Checkbox(
                    label=ejercicio,
                    active_color=PRIMARY_COLOR
                )

                checkboxes.append(checkbox)

                lista_ejercicios.controls.append(

                    ft.Container(
                        width=350,
                        padding=15,

                        border_radius=15,

                        border=ft.border.all(
                            1,
                            PRIMARY_COLOR
                        ),

                        content=checkbox
                    )
                )

        page.update()

    # -----------------------------
    # EVENTO BUSCADOR
    # -----------------------------
    def buscar(e):

        actualizar_lista()

    buscador.on_change = buscar

    # -----------------------------
    # GUARDAR RUTINA
    # -----------------------------
    def guardar_rutina(e):

        seleccionados = []

        for checkbox in checkboxes:

            if checkbox.value:

                seleccionados.append(
                    checkbox.label
                )

        # -----------------------------
        # AGREGAR EJERCICIOS
        # -----------------------------
        for ejercicio in seleccionados:

            rutina_usuario.agregar_ejercicio(
                rutina_nombre,
                dia_nombre,
                ejercicio
            )

        # -----------------------------
        # MENSAJE
        # -----------------------------
        mensaje.color = "green"

        mensaje.value = (
            f"{len(seleccionados)} ejercicios agregados "
            f"a {dia_nombre}"
        )

        page.update()

    # -----------------------------
    # CARGA INICIAL
    # -----------------------------
    actualizar_lista()

    # -----------------------------
    # CONTENIDO
    # -----------------------------
    content = ft.Container(
        width=400,
        padding=20,

        content=ft.Column(
            spacing=20,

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
                            ft.Icons.LIST_ALT,
                            size=60,
                            color=PRIMARY_COLOR
                        ),

                        ft.Text(
                            grupo_muscular,
                            size=30,
                            weight="bold"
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
                # BUSCADOR
                # -----------------------------
                buscador,

                # -----------------------------
                # LISTA
                # -----------------------------
                lista_ejercicios,

                # -----------------------------
                # BOTÓN GUARDAR
                # -----------------------------
                ft.FilledButton(
                    "Guardar ejercicios",
                    width=350,

                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_COLOR,
                        color="black"
                    ),

                    on_click=guardar_rutina
                ),

                mensaje,

                # -----------------------------
                # VER RUTINA
                # -----------------------------
                ft.OutlinedButton(
                    "Ver rutina",

                    width=350,

                    on_click=lambda _: page.go(
                        f"/ejercicios/rutina/{rutina_nombre}"
                    )
                ),

                # -----------------------------
                # VOLVER
                # -----------------------------
                ft.TextButton(
                    "Volver",

                    on_click=lambda _: page.go(
                        f"/ejercicios/grupos/"
                        f"{rutina_nombre}/"
                        f"{dia_nombre}"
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
            f"/ejercicios/selector/"
            f"{rutina_nombre}/"
            f"{dia_nombre}/"
            f"{grupo_muscular}"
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