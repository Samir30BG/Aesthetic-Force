import flet as ft

from components.layout import base_layout

from modules.api_client import (
    add_food,
    get_foods
)

from modules.nutricion import (
    calcular_plan_nutricional
)


# ---------------------------------
# OBJETO TEMPORAL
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


def nutricion_view(
    page,
    current_user,
    PRIMARY_COLOR,
    top_bar,
    bg_dark,
    bg_light
):

    # -----------------------------
    # VALIDACIÓN
    # -----------------------------
    if not current_user:

        return ft.View(
            route="/nutricion",
            controls=[
                ft.Text("No hay usuario activo")
            ]
        )

    # -----------------------------
    # OBTENER COMIDAS
    # -----------------------------
    comidas = get_foods(current_user["id"])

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
    # TOTALES
    # -----------------------------
    total_calorias = sum(
        comida["calorias"]
        for comida in comidas
    )

    total_proteinas = sum(
        comida["proteinas"]
        for comida in comidas
    )

    total_carbs = sum(
        comida["carbohidratos"]
        for comida in comidas
    )

    total_grasas = sum(
        comida["grasas"]
        for comida in comidas
    )

    # -----------------------------
    # INPUTS
    # -----------------------------
    def styled_input(label):

        return ft.TextField(

            label=label,

            width=350,

            border_color=PRIMARY_COLOR,

            focused_border_color=PRIMARY_COLOR,

            label_style=ft.TextStyle(
                color=PRIMARY_COLOR
            ),

            cursor_color=PRIMARY_COLOR
        )

    nombre_comida = styled_input(
        "Comida"
    )

    calorias = styled_input(
        "Calorías"
    )

    proteinas = styled_input(
        "Proteínas"
    )

    carbohidratos = styled_input(
        "Carbohidratos"
    )

    grasas = styled_input(
        "Grasas"
    )

    mensaje = ft.Text()

    # -----------------------------
    # LISTA DINÁMICA
    # -----------------------------
    lista_comidas = ft.Column(
        spacing=10
    )

    def actualizar_lista():

        lista_comidas.controls.clear()

        for comida in comidas:

            lista_comidas.controls.append(

                ft.Container(

                    width=350,

                    padding=15,

                    border=ft.border.all(
                        1,
                        PRIMARY_COLOR
                    ),

                    border_radius=15,

                    content=ft.Column(

                        spacing=5,

                        controls=[

                            ft.Text(
                                comida["nombre"],
                                size=16,
                                weight="bold"
                            ),

                            ft.Text(
                                f"🔥 "
                                f"{comida['calorias']} kcal"
                            ),

                            ft.Text(
                                f"🥩 "
                                f"{comida['proteinas']} g proteína"
                            ),

                            ft.Text(
                                f"🍚 "
                                f"{comida['carbohidratos']} g carbs"
                            ),

                            ft.Text(
                                f"🥑 "
                                f"{comida['grasas']} g grasas"
                            ),
                        ]
                    )
                )
            )

    actualizar_lista()

    # -----------------------------
    # AGREGAR COMIDA
    # -----------------------------
    def agregar(e):

        nonlocal total_calorias
        nonlocal total_proteinas
        nonlocal total_carbs
        nonlocal total_grasas

        try:

            data = {

                "usuario": current_user["id"],

                "nombre": nombre_comida.value,

                "calorias": float(
                    calorias.value
                ),

                "proteinas": float(
                    proteinas.value
                ),

                "carbohidratos": float(
                    carbohidratos.value
                ),

                "grasas": float(
                    grasas.value
                )
            }

            response = add_food(data)

            if response["success"]:

                comidas.append(data)

                total_calorias += data["calorias"]
                total_proteinas += data["proteinas"]
                total_carbs += data["carbohidratos"]
                total_grasas += data["grasas"]

                actualizar_lista()

                mensaje.color = "green"

                mensaje.value = (
                    "Comida agregada"
                )

                nombre_comida.value = ""
                calorias.value = ""
                proteinas.value = ""
                carbohidratos.value = ""
                grasas.value = ""

                page.go("/nutricion")

            else:

                mensaje.color = "red"

                mensaje.value = response.get(
                    "message",
                    "Error"
                )

        except Exception as ex:

            mensaje.color = "red"

            mensaje.value = (
                f"Error: {ex}"
            )

        page.update()

    # -----------------------------
    # CONTENIDO
    # -----------------------------
    content = ft.Container(

        width=400,

        padding=20,

        content=ft.Column(

            spacing=20,

            scroll=ft.ScrollMode.AUTO,

            horizontal_alignment=(
                ft.CrossAxisAlignment.CENTER
            ),

            controls=[

                # -----------------------------
                # TÍTULO
                # -----------------------------
                ft.Text(
                    "Nutrición",

                    size=30,

                    weight="bold"
                ),

                # -----------------------------
                # RESUMEN
                # -----------------------------
                ft.Container(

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
                                f"🔥 "
                                f"{total_calorias:.0f} / "
                                f"{objetivo_calorias} kcal",

                                size=18,

                                weight="bold"
                            ),

                            ft.ProgressBar(
                                value=(
                                    min(total_calorias / objetivo_calorias, 1)
                                    if objetivo_calorias > 0
                                    else 0
                                ),

                                color=PRIMARY_COLOR
                            ),

                            ft.Text(
                                f"🥩 "
                                f"{total_proteinas:.0f} / "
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

                            ft.Text(
                                f"🍚 "
                                f"{total_carbs:.0f} / "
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

                            ft.Text(
                                f"🥑 "
                                f"{total_grasas:.0f} / "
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
                ),

                # -----------------------------
                # FORMULARIO
                # -----------------------------
                ft.Text(
                    "Agregar comida",

                    size=20,

                    weight="bold"
                ),

                nombre_comida,
                calorias,
                proteinas,
                carbohidratos,
                grasas,

                ft.FilledButton(

                    "Agregar comida",

                    width=350,

                    style=ft.ButtonStyle(
                        bgcolor=PRIMARY_COLOR,
                        color="black"
                    ),

                    on_click=agregar
                ),

                mensaje,

                # -----------------------------
                # LISTA
                # -----------------------------
                ft.Text(
                    "Registro diario",

                    size=20,

                    weight="bold"
                ),

                lista_comidas,

                # -----------------------------
                # BOTONES
                # -----------------------------
                ft.Row(

                    alignment=(
                        ft.MainAxisAlignment.CENTER
                    ),

                    controls=[

                        ft.OutlinedButton(
                            "Dashboard",

                            on_click=lambda _:
                            page.go("/dashboard")
                        ),

                        ft.OutlinedButton(
                            "Perfil",

                            on_click=lambda _:
                            page.go("/profile")
                        ),

                        ft.OutlinedButton(
                            "Ejercicios",

                            on_click=lambda _:
                            page.go("/ejercicios")
                        ),

                        ft.FilledButton(
                            "IA",

                            bgcolor=PRIMARY_COLOR,

                            color="black",

                            on_click=lambda _:
                            page.go("/ia")
                        ),
                    ]
                ),

                ft.Container(height=50),
            ]
        )
    )

    # -----------------------------
    # VIEW
    # -----------------------------
    return ft.View(

        route="/nutricion",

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