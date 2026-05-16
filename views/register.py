import flet as ft

from components.layout import base_layout
from modules.api_client import register_user


def register_view(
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
            label_style=ft.TextStyle(color=PRIMARY_COLOR),
            cursor_color=PRIMARY_COLOR
        )

    nombre = styled_input("Nombre")
    edad = styled_input("Edad")
    altura = styled_input("Altura (cm)")
    peso = styled_input("Peso (kg)")
    password = styled_input("Contraseña", password=True)

    # -----------------------------
    # DROPDOWNS
    # -----------------------------
    genero = ft.Dropdown(
        width=350,
        label="Género",
        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,
        label_style=ft.TextStyle(color=PRIMARY_COLOR),
        options=[
            ft.dropdown.Option("masculino"),
            ft.dropdown.Option("femenino"),
        ]
    )

    objetivo = ft.Dropdown(
        width=350,
        label="Objetivo",
        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,
        label_style=ft.TextStyle(color=PRIMARY_COLOR),
        options=[
            ft.dropdown.Option("subir"),
            ft.dropdown.Option("mantener"),
            ft.dropdown.Option("bajar"),
        ]
    )

    actividad = ft.Dropdown(
        width=350,
        label="Actividad",
        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,
        label_style=ft.TextStyle(color=PRIMARY_COLOR),
        options=[
            ft.dropdown.Option("1", "Baja"),
            ft.dropdown.Option("2", "Media"),
            ft.dropdown.Option("3", "Alta"),
        ]
    )

    resultado = ft.Text(color="red")

    # -----------------------------
    # REGISTER API
    # -----------------------------
    def registrar(e):

        try:

            data = {
                "nombre": nombre.value,
                "edad": int(edad.value),
                "altura": float(altura.value),
                "peso": float(peso.value),
                "genero": genero.value,
                "objetivo": objetivo.value,
                "password": password.value
            }

            response = register_user(data)

            # 🔥 CORREGIDO
            if response["success"]:

                resultado.color = "green"
                resultado.value = "Usuario creado correctamente"

                page.update()

                page.go("/login")

            else:
                resultado.color = "red"
                resultado.value = response["message"]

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
            scroll=ft.ScrollMode.AUTO,
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[

                ft.Text(
                    "Registro",
                    size=30,
                    weight="bold"
                ),

                nombre,
                edad,
                altura,
                peso,
                password,

                genero,
                objetivo,
                actividad,

                ft.FilledButton(
                    "Crear cuenta",
                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_COLOR,
                        color="black"
                    ),
                    width=350,
                    on_click=registrar
                ),

                resultado,

                ft.TextButton(
                    "Volver",
                    on_click=lambda _: page.go("/")
                ),

                ft.Container(height=40),
            ]
        )
    )

    return ft.View(
        route="/register",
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