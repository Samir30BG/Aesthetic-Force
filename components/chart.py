import matplotlib.pyplot as plt
import os
import flet as ft
import time

RUTA_IMG = f"data/grafica_peso_{int(time.time())}.png"


def generar_grafica_peso(historial):

    if not historial or len(historial) == 0:
        return ft.Text("Sin datos para mostrar")

    os.makedirs("data", exist_ok=True)

    ruta = f"data/grafica_peso_{int(time.time())}.png"

    plt.figure()
    plt.plot(historial, marker="o")
    plt.title("Progreso de peso")
    plt.xlabel("Registro")
    plt.ylabel("Peso (kg)")
    plt.grid()

    plt.savefig(ruta)
    plt.close()

    return ft.Image(
        src=ruta,
        width=400,
        height=300,
        fit="contain"
    )