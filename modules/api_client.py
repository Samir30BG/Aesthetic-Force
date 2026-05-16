import requests

BASE_URL = "http://127.0.0.1:5000"


# -----------------------------------
# HELPER RESPONSE
# -----------------------------------
def safe_json(response):

    try:
        return response.json()

    except:
        return {
            "status": "error",
            "message": (
                f"Error del servidor ({response.status_code})"
            )
        }


# -----------------------------------
# REGISTER
# -----------------------------------
def register_user(data):

    try:

        response = requests.post(
            f"{BASE_URL}/register",
            json=data
        )

        return safe_json(response)

    except Exception as ex:

        return {
            "status": "error",
            "message": str(ex)
        }


# -----------------------------------
# LOGIN
# -----------------------------------
def login_user(nombre, password):

    try:

        response = requests.post(
            f"{BASE_URL}/login",
            json={
                "nombre": nombre,
                "password": password
            }
        )

        return safe_json(response)

    except Exception as ex:

        return {
            "status": "error",
            "message": str(ex)
        }


# -----------------------------------
# AGREGAR COMIDA
# -----------------------------------
def add_food(data):

    try:

        response = requests.post(
            f"{BASE_URL}/food",
            json=data
        )

        return safe_json(response)

    except Exception as ex:

        return {
            "status": "error",
            "message": str(ex)
        }


# -----------------------------------
# OBTENER COMIDAS
# -----------------------------------
def get_foods(user_id):

    try:

        response = requests.get(
            f"{BASE_URL}/foods/{user_id}"
        )

        data = safe_json(response)

        if isinstance(data, list):
            return data

        return []

    except:

        return []


# -----------------------------------
# ACTUALIZAR PESO
# -----------------------------------
def update_weight(nombre, peso):

    try:

        response = requests.put(
            f"{BASE_URL}/update_weight",
            json={
                "nombre": nombre,
                "peso": peso
            }
        )

        return safe_json(response)

    except Exception as ex:

        return {
            "status": "error",
            "message": str(ex)
        }


# -----------------------------------
# HISTORIAL PESO
# -----------------------------------
def get_weight_history(nombre):

    try:

        response = requests.get(
            f"{BASE_URL}/weight_history/{nombre}"
        )

        data = safe_json(response)

        if isinstance(data, list):
            return data

        return []

    except:

        return []


# -----------------------------------
# OBTENER USUARIOS
# -----------------------------------
def get_users():

    try:

        response = requests.get(
            f"{BASE_URL}/users"
        )

        data = safe_json(response)

        if isinstance(data, list):
            return data

        return []

    except:

        return []


# -----------------------------------
# ELIMINAR USUARIO
# -----------------------------------
def delete_user(user_id):

    try:

        response = requests.delete(
            f"{BASE_URL}/users/{user_id}"
        )

        return safe_json(response)

    except Exception as ex:

        return {
            "status": "error",
            "message": str(ex)
        }


# -----------------------------------
# ACTUALIZAR USUARIO
# -----------------------------------
def update_user(user_id, data):

    try:

        response = requests.put(
            f"{BASE_URL}/users/{user_id}",
            json=data
        )

        return safe_json(response)

    except Exception as ex:

        return {
            "status": "error",
            "message": str(ex)
        }
   
    
# -----------------------------------
# CHAT IA
# -----------------------------------
def chat_ia(mensaje, usuario):

    try:

        response = requests.post(
            f"{BASE_URL}/chat",
            json={
                "mensaje": mensaje,
                "usuario": usuario
            }
        )

        return safe_json(response)

    except Exception as ex:

        return {
            "success": False,
            "message": str(ex)
        }