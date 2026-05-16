import flet as ft
import asyncio

# -----------------------------
# VIEWS
# -----------------------------
from views.home import home_view
from views.login import login_view
from views.register import register_view

from views.dashboard import dashboard_view
from views.profile import profile_view
from views.nutricion import nutricion_view

from views.ejercicios import ejercicios_view
from views.ejercicios_grupo import ejercicios_grupo_view
from views.ejercicios_selector import ejercicios_selector_view
from views.rutina_detalle import rutina_detalle_view

from views.ia_chat import ia_chat_view

# -----------------------------
# ADMIN
# -----------------------------
from views.admin_dashboard import admin_dashboard_view
from views.admin_users import admin_users_view
from views.admin_rutinas import admin_rutinas_view

# -----------------------------
# MANAGER
# -----------------------------
from modules.rutina_manager import RutinaManager

# -----------------------------
# CONFIG
# -----------------------------
PRIMARY_COLOR = "#D4AF37"

BACKGROUND_DARK = "#000000"
BACKGROUND_LIGHT = "#FFFFFF"


def main(page: ft.Page):

    # -----------------------------
    # PAGE CONFIG
    # -----------------------------
    page.title = "Aesthetic Force"

    page.theme_mode = ft.ThemeMode.DARK

    page.padding = 0
    page.spacing = 0

    page.window_width = 430
    page.window_height = 950

    page.scroll = ft.ScrollMode.AUTO

    # -----------------------------
    # GLOBAL STATE
    # -----------------------------
    current_user = None

    rutina_manager = RutinaManager()

    # -----------------------------
    # SET USER
    # -----------------------------
    def set_current_user(user):

        nonlocal current_user

        current_user = user

    # -----------------------------
    # LANGUAGE
    # -----------------------------
    current_language = ft.Text(
        "ES",
        color=PRIMARY_COLOR
    )

    def toggle_language(e):

        current_language.value = (
            "EN"
            if current_language.value == "ES"
            else "ES"
        )

        page.update()

    # -----------------------------
    # THEME
    # -----------------------------
    def toggle_theme(e):

        page.theme_mode = (
            ft.ThemeMode.LIGHT
            if page.theme_mode == ft.ThemeMode.DARK
            else ft.ThemeMode.DARK
        )

        route_change(None)

    # -----------------------------
    # TOP BAR
    # -----------------------------
    def top_bar():

        return ft.Container(
            padding=15,

            content=ft.Row(
                alignment=ft.MainAxisAlignment.END,

                controls=[

                    ft.IconButton(
                        icon=ft.Icons.DARK_MODE,
                        icon_color=PRIMARY_COLOR,
                        on_click=toggle_theme,
                    ),

                    ft.TextButton(
                        content=current_language,
                        on_click=toggle_language,
                    ),
                ],
            )
        )

    # -----------------------------
    # ESFERA
    # -----------------------------
    sphere_glow = ft.Container(
        width=220,
        height=220,

        border_radius=110,

        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=40,
            color=PRIMARY_COLOR,
        ),

        gradient=ft.RadialGradient(
            colors=[
                PRIMARY_COLOR,
                "#000000"
            ]
        ),

        animate=ft.Animation(
            900,
            ft.AnimationCurve.EASE_IN_OUT
        ),
    )

    # -----------------------------
    # CONTENEDOR FIJO
    # -----------------------------
    sphere = ft.Container(
        width=260,
        height=260,

        alignment=ft.Alignment(0, 0),

        content=sphere_glow
    )

    # -----------------------------
    # ANIMACIÓN
    # -----------------------------
    async def loop_animacion():

        import random

        while True:

            try:

                size = random.randint(180, 230)

                sphere_glow.width = size
                sphere_glow.height = size
                sphere_glow.border_radius = size / 2

                sphere_glow.update()

            except:
                pass

            await asyncio.sleep(0.8)

    # -----------------------------
    # ROUTER
    # -----------------------------
    def route_change(route):

        nonlocal current_user

        page.views.clear()

        # -----------------------------
        # HOME
        # -----------------------------
        if page.route == "/":

            page.views.append(

                home_view(
                    page,
                    sphere,
                    top_bar,
                    PRIMARY_COLOR,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    current_user
                )
            )

        # -----------------------------
        # LOGIN
        # -----------------------------
        elif page.route == "/login":

            page.views.append(

                login_view(
                    page,
                    PRIMARY_COLOR,
                    set_current_user,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT
                )
            )

        # -----------------------------
        # REGISTER
        # -----------------------------
        elif page.route == "/register":

            page.views.append(

                register_view(
                    page,
                    PRIMARY_COLOR,
                    set_current_user,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT
                )
            )

        # -----------------------------
        # DASHBOARD
        # -----------------------------
        elif page.route == "/dashboard":

            if not current_user:

                page.go("/")
                return

            page.views.append(

                dashboard_view(
                    page,
                    current_user,
                    [],
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR,
                    sphere
                )
            )

        # -----------------------------
        # PROFILE
        # -----------------------------
        elif page.route == "/profile":

            if not current_user:

                page.go("/")
                return

            page.views.append(

                profile_view(
                    page,
                    current_user,
                    None,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # -----------------------------
        # NUTRICIÓN
        # -----------------------------
        elif page.route == "/nutricion":

            if not current_user:

                page.go("/")
                return

            page.views.append(

                nutricion_view(
                    page,
                    current_user,
                    PRIMARY_COLOR,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT
                )
            )

        # -----------------------------
        # EJERCICIOS
        # -----------------------------
        elif page.route == "/ejercicios":

            if not current_user:

                page.go("/")
                return

            page.views.append(

                ejercicios_view(
                    page,
                    current_user,
                    rutina_manager,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # -----------------------------
        # RUTINA DETALLE
        # -----------------------------
        elif "/ejercicios/rutina/" in page.route:

            nombre_rutina = (
                page.route
                .replace("/ejercicios/rutina/", "")
            )

            page.views.append(

                rutina_detalle_view(
                    page,
                    nombre_rutina,
                    rutina_manager,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # -----------------------------
        # GRUPOS MUSCULARES
        # -----------------------------
        elif "/ejercicios/grupos/" in page.route:

            partes = (
                page.route
                .replace("/ejercicios/grupos/", "")
                .split("/")
            )

            rutina_nombre = partes[0]
            dia_nombre = partes[1]

            page.views.append(

                ejercicios_grupo_view(
                    page,
                    rutina_nombre,
                    dia_nombre,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # -----------------------------
        # SELECTOR EJERCICIOS
        # -----------------------------
        elif "/ejercicios/selector/" in page.route:

            partes = (
                page.route
                .replace("/ejercicios/selector/", "")
                .split("/")
            )

            rutina_nombre = partes[0]
            dia_nombre = partes[1]
            grupo_muscular = partes[2]

            page.views.append(

                ejercicios_selector_view(
                    page,
                    rutina_nombre,
                    dia_nombre,
                    grupo_muscular,
                    rutina_manager,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # -----------------------------
        # IA CHAT
        # -----------------------------
        elif page.route == "/ia":

            if not current_user:

                page.go("/")
                return

            page.views.append(

                ia_chat_view(
                    page,
                    current_user,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # =============================
        # ADMIN DASHBOARD
        # =============================
        elif page.route == "/admin":

            page.views.append(

                admin_dashboard_view(
                    page,
                    current_user,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # =============================
        # ADMIN USERS
        # =============================
        elif page.route == "/admin/users":

            page.views.append(

                admin_users_view(
                    page,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # =============================
        # ADMIN RUTINAS
        # =============================
        elif page.route == "/admin/rutinas":

            page.views.append(

                admin_rutinas_view(
                    page,
                    rutina_manager,
                    top_bar,
                    BACKGROUND_DARK,
                    BACKGROUND_LIGHT,
                    PRIMARY_COLOR
                )
            )

        # -----------------------------
        # LOGOUT
        # -----------------------------
        elif page.route == "/logout":

            current_user = None

            page.go("/")

            return

        # -----------------------------
        # UPDATE
        # -----------------------------
        page.update()

    # -----------------------------
    # ROUTE EVENT
    # -----------------------------
    page.on_route_change = route_change

    # -----------------------------
    # START
    # -----------------------------
    page.route = "/"

    route_change(None)

# -----------------------------
# RUN
# -----------------------------
ft.run(
    main,
    assets_dir="assets"
)