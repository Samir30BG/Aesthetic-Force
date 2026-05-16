import flet as ft

from components.layout import base_layout

from modules.api_client import chat_ia


def ia_chat_view(
    page,
    current_user,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # ---------------------------------
    # MENSAJES
    # ---------------------------------
    chat_column = ft.Column(
        spacing=15,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    # ---------------------------------
    # INPUT
    # ---------------------------------
    mensaje_input = ft.TextField(
        hint_text="Escribe tu pregunta...",

        expand=True,

        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,

        cursor_color=PRIMARY_COLOR,

        multiline=True,
        min_lines=1,
        max_lines=4
    )

    # ---------------------------------
    # BURBUJA MENSAJE
    # ---------------------------------
    def bubble(
        texto,
        es_usuario=False
    ):

        return ft.Row(
            alignment=(
                ft.MainAxisAlignment.END
                if es_usuario
                else ft.MainAxisAlignment.START
            ),

            controls=[

                ft.Container(
                    padding=15,

                    border_radius=20,

                    bgcolor=(
                        PRIMARY_COLOR
                        if es_usuario
                        else "#1E1E1E"
                    ),

                    width=300,

                    content=ft.Text(
                        texto,

                        color=(
                            "black"
                            if es_usuario
                            else "white"
                        ),

                        size=15
                    )
                )
            ]
        )

    # ---------------------------------
    # ENVIAR MENSAJE
    # ---------------------------------
    def enviar_mensaje(e):

        mensaje = (
            mensaje_input.value.strip()
            if mensaje_input.value
            else ""
        )

        if mensaje == "":
            return

        # ---------------------------------
        # MENSAJE USUARIO
        # ---------------------------------
        chat_column.controls.append(

            bubble(
                mensaje,
                True
            )
        )

        page.update()

        mensaje_input.value = ""

        # ---------------------------------
        # LOADING IA
        # ---------------------------------
        loading = ft.Row(
            alignment=ft.MainAxisAlignment.START,

            controls=[

                ft.ProgressRing(
                    width=20,
                    height=20,
                    color=PRIMARY_COLOR
                )
            ]
        )

        chat_column.controls.append(
            loading
        )

        page.update()

        # ---------------------------------
        # RESPUESTA IA
        # ---------------------------------
        try:

            response = chat_ia(
                mensaje,
                current_user
            )

            chat_column.controls.remove(
                loading
            )

            if response.get("success"):

                respuesta = response.get(
                    "response",
                    "Sin respuesta"
                )

            else:

                respuesta = response.get(
                    "message",
                    "Error desconocido"
                )

            chat_column.controls.append(

                bubble(
                    respuesta,
                    False
                )
            )

        except Exception as ex:

            chat_column.controls.remove(
                loading
            )

            chat_column.controls.append(

                bubble(
                    f"Error: {str(ex)}",
                    False
                )
            )

        page.update()

    # ---------------------------------
    # HEADER
    # ---------------------------------
    header = ft.Column(
        spacing=10,

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,

        controls=[

            ft.Icon(
                ft.Icons.SMART_TOY,
                size=70,
                color=PRIMARY_COLOR
            ),

            ft.Text(
                "AI Fitness Coach",
                size=30,
                weight="bold"
            ),

            ft.Text(
                (
                    "Pregunta sobre rutinas, "
                    "nutrición, hipertrofia "
                    "y entrenamiento."
                ),

                size=14,
                color="white70",

                text_align=ft.TextAlign.CENTER
            )
        ]
    )

    # ---------------------------------
    # CONTENT
    # ---------------------------------
    content = ft.Container(
        width=400,
        padding=20,

        content=ft.Column(
            expand=True,

            spacing=20,

            controls=[

                header,

                # ---------------------------------
                # CHAT
                # ---------------------------------
                ft.Container(
                    expand=True,

                    border_radius=20,

                    border=ft.border.all(
                        1,
                        PRIMARY_COLOR
                    ),

                    padding=15,

                    content=chat_column
                ),

                # ---------------------------------
                # INPUT ROW
                # ---------------------------------
                ft.Row(
                    spacing=10,

                    controls=[

                        mensaje_input,

                        ft.IconButton(
                            icon=ft.Icons.SEND,

                            icon_color=PRIMARY_COLOR,

                            on_click=enviar_mensaje
                        )
                    ]
                ),

                # ---------------------------------
                # VOLVER
                # ---------------------------------
                ft.TextButton(
                    "Volver",

                    on_click=lambda _:
                    page.go("/dashboard")
                )
            ]
        )
    )

    # ---------------------------------
    # VIEW
    # ---------------------------------
    return ft.View(
        route="/ia",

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