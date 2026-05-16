class RutinaManager:

    def __init__(self):

        # ---------------------------------
        # RUTINAS PREDETERMINADAS
        # ---------------------------------
        self.rutinas = {

            # =================================
            # PUSH PULL LEGS
            # =================================
            "Push Pull Legs": {

                "dias": [

                    {
                        "nombre": "Día 1 - Push",
                        "ejercicios": [

                            "Press inclinado con mancuernas",
                            "Press inclinado en smith",
                            "Press plano en hammer",
                            "Aperturas en peck deck",
                            "Elevaciones laterales en polea",
                            "Press militar",
                            "Extensión de tríceps en polea",
                            "Fondos para tríceps"
                        ]
                    },

                    {
                        "nombre": "Día 2 - Pull",
                        "ejercicios": [

                            "Dominadas",
                            "Jalón al pecho",
                            "Remo con barra",
                            "Remo en máquina",
                            "Pullover en polea",
                            "Curl bíceps barra Z",
                            "Curl martillo",
                            "Curl inclinado"
                        ]
                    },

                    {
                        "nombre": "Día 3 - Legs",
                        "ejercicios": [

                            "Sentadilla",
                            "Prensa",
                            "Peso muerto rumano",
                            "Curl femoral",
                            "Extensión de cuádriceps",
                            "Hip thrust",
                            "Pantorrillas sentado"
                        ]
                    },

                    {
                        "nombre": "Día 4 - Descanso",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 5 - Push",
                        "ejercicios": [

                            "Press plano barra",
                            "Press inclinado mancuernas",
                            "Cruce de poleas",
                            "Elevaciones laterales",
                            "Press militar mancuernas",
                            "Extensión tríceps unilateral"
                        ]
                    },

                    {
                        "nombre": "Día 6 - Pull",
                        "ejercicios": [

                            "Remo T",
                            "Jalón cerrado",
                            "Remo mancuerna",
                            "Facepull",
                            "Curl barra recta",
                            "Curl concentrado"
                        ]
                    },

                    {
                        "nombre": "Día 7 - Descanso",
                        "ejercicios": []
                    }
                ]
            },

            # =================================
            # ARNOLD SPLIT
            # =================================
            "Arnold Split": {

                "dias": [

                    {
                        "nombre": "Día 1 - Pecho y Espalda",
                        "ejercicios": [

                            "Press banca",
                            "Press inclinado",
                            "Aperturas",
                            "Dominadas",
                            "Remo barra",
                            "Pullover"
                        ]
                    },

                    {
                        "nombre": "Día 2 - Hombro y Brazos",
                        "ejercicios": [

                            "Press militar",
                            "Elevaciones laterales",
                            "Pájaros",
                            "Curl bíceps",
                            "Curl martillo",
                            "Extensión tríceps",
                            "Fondos"
                        ]
                    },

                    {
                        "nombre": "Día 3 - Pierna",
                        "ejercicios": [

                            "Sentadilla",
                            "Peso muerto rumano",
                            "Prensa",
                            "Hip thrust",
                            "Pantorrillas"
                        ]
                    },

                    {
                        "nombre": "Día 4 - Pecho y Espalda",
                        "ejercicios": [

                            "Press inclinado smith",
                            "Cruce poleas",
                            "Remo máquina",
                            "Jalón pecho"
                        ]
                    },

                    {
                        "nombre": "Día 5 - Hombro y Brazos",
                        "ejercicios": [

                            "Elevaciones laterales polea",
                            "Curl inclinado",
                            "Curl barra Z",
                            "Tríceps cuerda"
                        ]
                    },

                    {
                        "nombre": "Día 6 - Pierna",
                        "ejercicios": [

                            "Hack squat",
                            "Curl femoral",
                            "Extensión cuádriceps",
                            "Pantorrillas"
                        ]
                    },

                    {
                        "nombre": "Día 7 - Descanso",
                        "ejercicios": []
                    }
                ]
            },

            # =================================
            # UPPER LOWER
            # =================================
            "Upper Lower": {

                "dias": [

                    {
                        "nombre": "Día 1 - Upper",
                        "ejercicios": [

                            "Press banca",
                            "Dominadas",
                            "Remo barra",
                            "Press militar",
                            "Curl bíceps",
                            "Tríceps polea"
                        ]
                    },

                    {
                        "nombre": "Día 2 - Lower",
                        "ejercicios": [

                            "Sentadilla",
                            "Prensa",
                            "Peso muerto rumano",
                            "Hip thrust",
                            "Pantorrillas"
                        ]
                    },

                    {
                        "nombre": "Día 3 - Descanso",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 4 - Upper",
                        "ejercicios": [

                            "Press inclinado",
                            "Remo máquina",
                            "Elevaciones laterales",
                            "Curl martillo",
                            "Fondos"
                        ]
                    },

                    {
                        "nombre": "Día 5 - Lower",
                        "ejercicios": [

                            "Hack squat",
                            "Curl femoral",
                            "Extensión cuádriceps",
                            "Pantorrillas sentado"
                        ]
                    },

                    {
                        "nombre": "Día 6 - Descanso",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 7 - Descanso",
                        "ejercicios": []
                    }
                ]
            }
        }

    # ---------------------------------
    # OBTENER RUTINAS
    # ---------------------------------
    def obtener_rutinas(self):

        return self.rutinas

    # ---------------------------------
    # OBTENER UNA
    # ---------------------------------
    def obtener_rutina(self, nombre):

        return self.rutinas.get(nombre)

    # ---------------------------------
    # CREAR RUTINA
    # ---------------------------------
    def crear_rutina(self, nombre):

        if nombre not in self.rutinas:

            self.rutinas[nombre] = {

                "dias": [

                    {
                        "nombre": "Día 1",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 2",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 3",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 4",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 5",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 6",
                        "ejercicios": []
                    },

                    {
                        "nombre": "Día 7",
                        "ejercicios": []
                    }
                ]
            }

    # ---------------------------------
    # AGREGAR EJERCICIO
    # ---------------------------------
    def agregar_ejercicio(
        self,
        rutina_nombre,
        dia_nombre,
        ejercicio
    ):

        rutina = self.obtener_rutina(
            rutina_nombre
        )

        if not rutina:
            return

        for dia in rutina["dias"]:

            if dia["nombre"] == dia_nombre:

                if ejercicio not in dia["ejercicios"]:

                    dia["ejercicios"].append(
                        ejercicio
                    )

    # ---------------------------------
    # ELIMINAR EJERCICIO
    # ---------------------------------
    def eliminar_ejercicio(
        self,
        rutina_nombre,
        dia_nombre,
        ejercicio
    ):

        rutina = self.obtener_rutina(
            rutina_nombre
        )

        if not rutina:
            return

        for dia in rutina["dias"]:

            if dia["nombre"] == dia_nombre:

                if ejercicio in dia["ejercicios"]:

                    dia["ejercicios"].remove(
                        ejercicio
                    )

    # ---------------------------------
    # AGREGAR DÍA
    # ---------------------------------
    def agregar_dia(
        self,
        rutina_nombre,
        dia_nombre
    ):

        rutina = self.obtener_rutina(
            rutina_nombre
        )

        if not rutina:
            return

        rutina["dias"].append({

            "nombre": dia_nombre,
            "ejercicios": []
        })

    # ---------------------------------
    # ELIMINAR DÍA
    # ---------------------------------
    def eliminar_dia(
        self,
        rutina_nombre,
        dia_nombre
    ):

        rutina = self.obtener_rutina(
            rutina_nombre
        )

        if not rutina:
            return

        rutina["dias"] = [

            dia
            for dia in rutina["dias"]
            if dia["nombre"] != dia_nombre
        ]