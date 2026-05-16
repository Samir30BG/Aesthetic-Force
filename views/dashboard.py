import flet as ft

from components.layout import base_layout
from modules.api_client import get_foods

from modules.nutricion import (
    calcular_plan_nutricional
)


# ---------------------------------
# OBJETO TEMPORAL USUARIO
# ---------------------------------
class UsuarioTemporal:

    def __init__(
        self,
        peso,
        altura,
        edad,
        genero,
        objetivo
    ):

        self.peso = peso
        self.altura = altura
        self.edad = edad
        self.genero = genero
        self.objetivo = objetivo


def dashboard_view(
    page,
    current_user,
    usuarios,
    top_bar,
    bg_dark,
    bg_light,
    PRIMARY_COLOR,
    sphere
):

    # -----------------------------
    # VALIDACIÓN
    # -----------------------------
    if not current_user:

        return ft.View(
            route="/dashboard",
            controls=[
                ft.Text("No hay usuario activo")
            ]
        )

    # -----------------------------
    # DATOS NUTRICIONALES
    # -----------------------------
    comidas = get_foods(current_user["id"])

    total_calorias = sum(
        c["calorias"] for c in comidas
    )

    total_proteinas = sum(
        c["proteinas"] for c in comidas
    )

    total_carbs = sum(
        c["carbohidratos"] for c in comidas
    )

    total_grasas = sum(
        c["grasas"] for c in comidas
    )

    # -----------------------------
    # USUARIO TEMPORAL
    # -----------------------------
    usuario_temp = UsuarioTemporal(

        peso=float(current_user["peso"]),
        altura=float(current_user["altura"]),
        edad=int(current_user["edad"]),
        genero=current_user["genero"],
        objetivo=current_user["objetivo"]
    )

    # -----------------------------
    # PLAN NUTRICIONAL
    # -----------------------------
    plan = calcular_plan_nutricional(
        usuario_temp,
        2
    )

    objetivo_calorias = plan["calorias"]
    objetivo_proteinas = plan["proteinas"]
    objetivo_carbs = plan["carbohidratos"]
    objetivo_grasas = plan["grasas"]

    # -----------------------------
    # CARD RESUMEN
    # -----------------------------
    resumen_card = ft.Container(

        width=350,

        padding=20,

        border=ft.border.all(
            2,
            PRIMARY_COLOR
        ),

        border_radius=20,

        content=ft.Column(
            spacing=15,

            controls=[

                ft.Text(
                    "Resumen Diario",
                    size=22,
                    weight="bold"
                ),

                # -----------------------------
                # CALORÍAS
                # -----------------------------
                ft.Text(
                    f"🔥 Calorías: "
                    f"{total_calorias:.0f} / "
                    f"{objetivo_calorias}"
                ),

                ft.ProgressBar(
                    value=(
                        min(total_calorias / objetivo_calorias, 1)
                        if objetivo_calorias > 0
                        else 0
                    ),

                    color=PRIMARY_COLOR
                ),

                # -----------------------------
                # PROTEÍNAS
                # -----------------------------
                ft.Text(
                    f"🥩 Proteínas: "
                    f"{total_proteinas:.0f} g / "
                    f"{objetivo_proteinas} g"
                ),

                ft.ProgressBar(
                    value=(
                        min(total_proteinas / objetivo_proteinas, 1)
                        if objetivo_proteinas > 0
                        else 0
                    ),

                    color=PRIMARY_COLOR
                ),

                # -----------------------------
                # CARBOHIDRATOS
                # -----------------------------
                ft.Text(
                    f"🍚 Carbohidratos: "
                    f"{total_carbs:.0f} g / "
                    f"{objetivo_carbs} g"
                ),

                ft.ProgressBar(
                    value=(
                        min(total_carbs / objetivo_carbs, 1)
                        if objetivo_carbs > 0
                        else 0
                    ),

                    color=PRIMARY_COLOR
                ),

                # -----------------------------
                # GRASAS
                # -----------------------------
                ft.Text(
                    f"🥑 Grasas: "
                    f"{total_grasas:.0f} g / "
                    f"{objetivo_grasas} g"
                ),

                ft.ProgressBar(
                    value=(
                        min(total_grasas / objetivo_grasas, 1)
                        if objetivo_grasas > 0
                        else 0
                    ),

                    color=PRIMARY_COLOR
                ),
            ]
        )
    )

    # -----------------------------
    # BOTONES PRINCIPALES
    # -----------------------------
    botones = ft.Column(

        spacing=15,

        horizontal_alignment=ft.CrossAxisAlignment.CENTER,

        controls=[

            ft.FilledButton(
                "Nutrición",

                width=300,

                style=ft.ButtonStyle(
                    bgcolor=PRIMARY_COLOR,
                    color="black"
                ),

                on_click=lambda _:
                page.go("/nutricion")
            ),

            ft.FilledButton(
                "Ejercicios",

                width=300,

                style=ft.ButtonStyle(
                    bgcolor=PRIMARY_COLOR,
                    color="black"
                ),

                on_click=lambda _:
                page.go("/ejercicios")
            ),

            ft.FilledButton(
                "Asistente IA",

                width=300,

                style=ft.ButtonStyle(
                    bgcolor=PRIMARY_COLOR,
                    color="black"
                ),

                on_click=lambda _:
                page.go("/ia")
            ),

            ft.OutlinedButton(
                "Perfil",

                width=300,

                on_click=lambda _:
                page.go("/profile")
            ),
        ]
    )

    # -----------------------------
    # FRASE MOTIVACIONAL
    # -----------------------------
    motivacion = ft.Container(

        width=350,

        padding=20,

        border_radius=20,

        bgcolor="#111111",

        content=ft.Text(
            "La disciplina supera a la motivación.",

            italic=True,

            size=18,

            text_align=ft.TextAlign.CENTER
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
                ft.Text(
                    f"Bienvenido "
                    f"{current_user['nombre']}",

                    size=30,
                    weight="bold"
                ),

                ft.Text(
                    "Aesthetic Force",

                    size=18,

                    color=PRIMARY_COLOR
                ),

                # -----------------------------
                # ESFERA SIMPLE
                # -----------------------------
                sphere,

                # -----------------------------
                # RESUMEN
                # -----------------------------
                resumen_card,

                # -----------------------------
                # BOTONES
                # -----------------------------
                botones,

                # -----------------------------
                # MOTIVACIÓN
                # -----------------------------
                motivacion,

                # -----------------------------
                # LOGOUT
                # -----------------------------
                ft.TextButton(
                    "Cerrar sesión",

                    on_click=lambda _:
                    page.go("/logout")
                ),

                ft.Container(height=40),
            ]
        )
    )

    # -----------------------------
    # VIEW
    # -----------------------------
    return ft.View(

        route="/dashboard",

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