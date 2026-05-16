import flet as ft

from components.layout import base_layout
from modules.api_client import login_user


def login_view(
    page,
    PRIMARY_COLOR,
    set_current_user,
    top_bar,
    bg_dark,
    bg_light
):

    # -----------------------------
    # INPUTS
    # -----------------------------
    def styled_input(label, password=False):

        return ft.TextField(
            label=label,
            password=password,
            width=350,

            border_color=PRIMARY_COLOR,
            focused_border_color=PRIMARY_COLOR,

            label_style=ft.TextStyle(
                color=PRIMARY_COLOR
            ),

            cursor_color=PRIMARY_COLOR
        )

    nombre = styled_input("Nombre")

    password = styled_input(
        "Contraseña",
        password=True
    )

    resultado = ft.Text(
        color="red"
    )

    # -----------------------------
    # LOGIN
    # -----------------------------
    def login(e):

        try:

            # ---------------------------------
            # ADMIN LOGIN
            # ---------------------------------
            if (
                nombre.value == "admin"
                and password.value == "admin123"
            ):

                set_current_user({
                    "nombre": "Administrador"
                })

                resultado.color = "green"

                resultado.value = (
                    "Acceso administrador concedido"
                )

                page.update()

                page.go("/admin")

                return

            # ---------------------------------
            # LOGIN NORMAL
            # ---------------------------------
            response = login_user(
                nombre.value,
                password.value
            )

            if response["success"]:

                user_data = response["user"]

                # guardar sesión
                set_current_user(user_data)

                resultado.color = "green"

                resultado.value = (
                    "Inicio de sesión exitoso"
                )

                page.update()

                page.go("/dashboard")

            else:

                resultado.color = "red"

                resultado.value = (
                    response["message"]
                )

        except Exception as ex:

            resultado.color = "red"

            resultado.value = f"Error: {ex}"

        page.update()

    # -----------------------------
    # CONTENT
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
                            ft.Icons.LOGIN,
                            size=70,
                            color=PRIMARY_COLOR
                        ),

                        ft.Text(
                            "Iniciar Sesión",
                            size=30,
                            weight="bold"
                        ),

                        ft.Text(
                            "Accede a tu cuenta",
                            color="white70"
                        )
                    ]
                ),

                # -----------------------------
                # INPUTS
                # -----------------------------
                nombre,
                password,

                # -----------------------------
                # BOTÓN LOGIN
                # -----------------------------
                ft.FilledButton(
                    "Entrar",
                    width=350,

                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_COLOR,
                        color="black"
                    ),

                    on_click=login
                ),

                # -----------------------------
                # RESULTADO
                # -----------------------------
                resultado,

                # -----------------------------
                # VOLVER
                # -----------------------------
                ft.TextButton(
                    "Volver",

                    on_click=lambda _: page.go("/")
                ),

                ft.Container(height=40),
            ]
        )
    )

    # -----------------------------
    # VIEW
    # -----------------------------
    return ft.View(
        route="/login",

        scroll=ft.ScrollMode.AUTO,

        controls=[
            base_layout(
                page,
                content,
                top_bar,
                bg_dark,
                bg_light
            )
        ],
    )