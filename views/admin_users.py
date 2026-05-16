import flet as ft

from components.layout import base_layout

from modules.api_client import (
    get_users,
    register_user,
    delete_user,
    update_user
)


def admin_users_view(
    page,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR
):

    # =====================================
    # INPUTS
    # =====================================
    nombre_input = ft.TextField(
        label="Nombre",
        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,
        width=350
    )

    password_input = ft.TextField(
        label="Contraseña",
        password=True,
        can_reveal_password=True,
        border_color=PRIMARY_COLOR,
        focused_border_color=PRIMARY_COLOR,
        width=350
    )

    rol_dropdown = ft.Dropdown(
        label="Rol",
        width=350,

        options=[
            ft.dropdown.Option("user"),
            ft.dropdown.Option("admin")
        ],

        value="user"
    )

    resultado = ft.Text()

    usuarios_column = ft.Column(
        spacing=15
    )

    usuario_editando = {
        "id": None
    }

    # =====================================
    # RECARGAR USUARIOS
    # =====================================
    def cargar_usuarios():

        usuarios_column.controls.clear()

        usuarios = get_users()

        if not usuarios:

            usuarios_column.controls.append(

                ft.Text(
                    "No hay usuarios"
                )
            )

            page.update()
            return

        for usuario in usuarios:

            usuarios_column.controls.append(

                crear_card_usuario(usuario)
            )

        page.update()

    # =====================================
    # LIMPIAR FORM
    # =====================================
    def limpiar_form():

        nombre_input.value = ""
        password_input.value = ""
        rol_dropdown.value = "user"

        usuario_editando["id"] = None

    # =====================================
    # CREAR / ACTUALIZAR
    # =====================================
    def guardar_usuario(e):

        nombre = nombre_input.value
        password = password_input.value
        rol = rol_dropdown.value

        if not nombre or not password:

            resultado.value = (
                "Completa todos los campos"
            )

            resultado.color = "red"

            page.update()
            return

        # =====================================
        # UPDATE
        # =====================================
        if usuario_editando["id"]:

            response = update_user(

                usuario_editando["id"],

                {
                    "nombre": nombre,
                    "password": password,
                    "rol": rol
                }
            )

            if response.get("success"):

                resultado.value = (
                    "Usuario actualizado"
                )

                resultado.color = "green"

            else:

                resultado.value = (
                    response.get(
                        "message",
                        "Error"
                    )
                )

                resultado.color = "red"

        # =====================================
        # CREATE
        # =====================================
        else:

            response = register_user({

                "nombre": nombre,
                "password": password,
                "edad": 0,
                "altura": 0,
                "peso": 0,
                "genero": "",
                "objetivo": "",
                "rol": rol
            })

            if response.get("success"):

                resultado.value = (
                    "Usuario creado"
                )

                resultado.color = "green"

            else:

                resultado.value = (
                    response.get(
                        "message",
                        "Error"
                    )
                )

                resultado.color = "red"

        limpiar_form()

        cargar_usuarios()

        page.update()

    # =====================================
    # ELIMINAR
    # =====================================
    def eliminar_usuario(user_id):

        response = delete_user(user_id)

        if response.get("success"):

            resultado.value = (
                "Usuario eliminado"
            )

            resultado.color = "green"

        else:

            resultado.value = (
                response.get(
                    "message",
                    "Error"
                )
            )

            resultado.color = "red"

        cargar_usuarios()

        page.update()

    # =====================================
    # EDITAR
    # =====================================
    def editar_usuario(usuario):

        usuario_editando["id"] = usuario["id"]

        nombre_input.value = usuario["nombre"]

        password_input.value = usuario["password"]

        rol_dropdown.value = usuario["rol"]

        resultado.value = (
            f"Editando: {usuario['nombre']}"
        )

        resultado.color = PRIMARY_COLOR

        page.update()

    # =====================================
    # CARD USUARIO
    # =====================================
    def crear_card_usuario(usuario):

        return ft.Container(

            width=350,

            padding=15,

            border_radius=15,

            border=ft.border.all(
                1,
                PRIMARY_COLOR
            ),

            content=ft.Column(

                spacing=10,

                controls=[

                    ft.Text(
                        usuario["nombre"],
                        size=20,
                        weight="bold"
                    ),

                    ft.Text(
                        f"Rol: {usuario['rol']}"
                    ),

                    ft.Row(

                        alignment=ft.MainAxisAlignment.END,

                        controls=[

                            ft.IconButton(
                                icon=ft.Icons.EDIT,
                                icon_color="blue",

                                on_click=lambda e,
                                u=usuario:
                                editar_usuario(u)
                            ),

                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                icon_color="red",

                                on_click=lambda e,
                                uid=usuario["id"]:
                                eliminar_usuario(uid)
                            )
                        ]
                    )
                ]
            )
        )

    # =====================================
    # CARGAR INICIAL
    # =====================================
    cargar_usuarios()

    # =====================================
    # CONTENT
    # =====================================
    content = ft.Container(

        width=400,

        padding=20,

        content=ft.Column(

            spacing=25,

            scroll=ft.ScrollMode.AUTO,

            horizontal_alignment=ft.CrossAxisAlignment.CENTER,

            controls=[

                ft.Icon(
                    ft.Icons.ADMIN_PANEL_SETTINGS,
                    size=80,
                    color=PRIMARY_COLOR
                ),

                ft.Text(
                    "CRUD Usuarios",
                    size=32,
                    weight="bold"
                ),

                # =====================================
                # FORM
                # =====================================
                nombre_input,

                password_input,

                rol_dropdown,

                ft.FilledButton(

                    "Guardar usuario",

                    width=350,

                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_COLOR,
                        color="black"
                    ),

                    on_click=guardar_usuario
                ),

                resultado,

                # =====================================
                # LISTA
                # =====================================
                ft.Text(
                    "Usuarios registrados",
                    size=24,
                    weight="bold"
                ),

                usuarios_column,

                ft.TextButton(
                    "Volver",
                    on_click=lambda _:
                    page.go("/admin")
                ),

                ft.Container(height=40)
            ]
        )
    )

    # =====================================
    # VIEW
    # =====================================
    return ft.View(

        route="/admin/users",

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