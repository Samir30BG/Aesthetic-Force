import flet as ft
from components.layout import base_layout

def result_view(page, current_user, top_bar, bg_dark, bg_light):

    if not current_user:
        content = ft.Text("No hay usuario activo")
    else:
        plan = getattr(current_user, "plan", {})

        content = ft.Column(
            controls=[
                ft.Text("Plan Nutricional", size=30, weight="bold"),

                ft.Text(f"Usuario: {current_user.nombre}", size=20),

                ft.Text(f"🔥 Calorías: {plan.get('calorias', 0)} kcal"),
                ft.Text(f"🥩 Proteínas: {plan.get('proteinas', 0)} g"),
                ft.Text(f"🍚 Carbohidratos: {plan.get('carbohidratos', 0)} g"),
                ft.Text(f"🥑 Grasas: {plan.get('grasas', 0)} g"),

                ft.FilledButton(
                    "Ir al perfil",
                    on_click=lambda _: page.go("/profile")
                ),

                ft.TextButton(
                    "Volver al inicio",
                    on_click=lambda _: page.go("/")
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )

    return ft.View(
        route="/result",
        controls=[
            base_layout(page, content, top_bar, bg_dark, bg_light)
        ],
    )