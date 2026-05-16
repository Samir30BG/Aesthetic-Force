import json
import os
from modules.usuario import Usuario

RUTA = "data/usuarios.json"


# -----------------------------
# GUARDAR USUARIOS
# -----------------------------
def guardar_usuarios(usuarios):
    os.makedirs("data", exist_ok=True)

    with open(RUTA, "w") as f:
        json.dump([u.to_dict() for u in usuarios], f, indent=4)


# -----------------------------
# CARGAR USUARIOS
# -----------------------------
def cargar_usuarios():

    if not os.path.exists(RUTA):
        return []

    try:
        with open(RUTA, "r") as f:
            contenido = f.read().strip()

            if not contenido:
                return []

            data = json.loads(contenido)

    except json.JSONDecodeError:
        return []

    # 🔥 Conversión correcta usando from_dict
    usuarios = [Usuario.from_dict(u) for u in data]

    return usuarios
    