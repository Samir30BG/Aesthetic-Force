import requests

# ===================================
# TOGETHER AI API KEY
# ===================================
API_KEY = "Poner API KEY aquí"

# ===================================
# URL API
# ===================================
URL = "https://api.together.xyz/v1/chat/completions"


# ===================================
# GENERAR RESPUESTA
# ===================================
def generar_respuesta(
    mensaje,
    usuario
):

    try:

        # -----------------------------------
        # DATOS USUARIO
        # -----------------------------------
        nombre = usuario.get(
            "nombre",
            "Usuario"
        )

        edad = usuario.get(
            "edad",
            "No especificada"
        )

        peso = usuario.get(
            "peso",
            "No especificado"
        )

        altura = usuario.get(
            "altura",
            "No especificada"
        )

        objetivo = usuario.get(
            "objetivo",
            "General"
        )

        genero = usuario.get(
            "genero",
            "No especificado"
        )

        # -----------------------------------
        # PROMPT
        # -----------------------------------
        prompt = f"""
        Eres un entrenador fitness profesional.

        Usuario:
        - Nombre: {nombre}
        - Edad: {edad}
        - Peso: {peso}
        - Altura: {altura}
        - Género: {genero}
        - Objetivo: {objetivo}

        Responde de manera:
        - clara
        - profesional
        - amigable
        - corta
        - útil

        Pregunta:
        {mensaje}
        """

        # -----------------------------------
        # HEADERS
        # -----------------------------------
        headers = {
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        }

        # -----------------------------------
        # DATA
        # -----------------------------------
        data = {

            "model": "meta-llama/Llama-3.3-70B-Instruct-Turbo-Free",

            "messages": [

                {
                    "role": "system",
                    "content": (
                        "Eres un coach fitness y nutrición."
                    )
                },

                {
                    "role": "user",
                    "content": prompt
                }
            ],

            "max_tokens": 300,
            "temperature": 0.7
        }

        # -----------------------------------
        # REQUEST
        # -----------------------------------
        response = requests.post(
            URL,
            headers=headers,
            json=data
        )

        resultado = response.json()

        print(resultado)

        # -----------------------------------
        # VALIDACIÓN ERROR
        # -----------------------------------
        if "error" in resultado:

            return (
                f"Error IA: "
                f"{resultado['error']}"
            )

        # -----------------------------------
        # RESPUESTA
        # -----------------------------------
        texto = resultado["choices"][0][
            "message"
        ]["content"]

        return texto

    except Exception as ex:

        return (
            f"Error IA: {str(ex)}"
        )