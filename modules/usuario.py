import hashlib

class Usuario:

    def __init__(
        self,
        nombre,
        edad,
        altura,
        peso,
        genero,
        objetivo,
        password=None,
        plan=None,
        password_hash=None,
        historial_peso=None,
        comidas=None
    ):
        self.nombre = nombre
        self.edad = int(edad)
        self.altura = float(altura)
        self.peso = float(peso)
        self.genero = genero.lower()
        self.objetivo = objetivo.lower()

        # 🔐 PASSWORD
        if password:
            self.password_hash = self._hash_password(password)
        else:
            self.password_hash = password_hash

        # 📊 PLAN NUTRICIONAL
        self.plan = plan if plan else {
            "calorias": 0,
            "proteinas": 0,
            "carbohidratos": 0,
            "grasas": 0
        }

        # 📈 HISTORIAL DE PESO
        self.historial_peso = historial_peso if historial_peso else [self.peso]

        # 🍽️ COMIDAS (estructura consistente)
        self.comidas = comidas if comidas else []

    # -----------------------------
    # 🔐 SEGURIDAD
    # -----------------------------
    def _hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def verificar_password(self, password):
        return self._hash_password(password) == self.password_hash

    # -----------------------------
    # 📈 PESO
    # -----------------------------
    def actualizar_peso(self, nuevo_peso):
        nuevo_peso = float(nuevo_peso)
        self.peso = nuevo_peso
        self.historial_peso.append(nuevo_peso)

    # -----------------------------
    # 🍽️ COMIDAS
    # -----------------------------
    def agregar_comida(self, nombre, calorias, proteinas, carbohidratos, grasas):
        comida = {
            "nombre": nombre,
            "calorias": float(calorias),
            "proteinas": float(proteinas),
            "carbohidratos": float(carbohidratos),  # 🔥 consistente
            "grasas": float(grasas)
        }
        self.comidas.append(comida)

    def limpiar_comidas(self):
        self.comidas = []

    # -----------------------------
    # 📊 MÉTRICAS
    # -----------------------------
    def calorias_consumidas(self):
        return sum(c["calorias"] for c in self.comidas)

    def proteinas_consumidas(self):
        return sum(c["proteinas"] for c in self.comidas)

    def carbohidratos_consumidos(self):
        return sum(c["carbohidratos"] for c in self.comidas)

    def grasas_consumidas(self):
        return sum(c["grasas"] for c in self.comidas)

    def calorias_restantes(self):
        return self.plan["calorias"] - self.calorias_consumidas()

    def obtener_totales(self):
        return {
            "calorias": self.calorias_consumidas(),
            "proteinas": self.proteinas_consumidas(),
            "carbohidratos": self.carbohidratos_consumidos(),
            "grasas": self.grasas_consumidas()
        }

    # -----------------------------
    # 💾 SERIALIZACIÓN
    # -----------------------------
    def to_dict(self):
        return {
            "nombre": self.nombre,
            "edad": self.edad,
            "altura": self.altura,
            "peso": self.peso,
            "genero": self.genero,
            "objetivo": self.objetivo,
            "password_hash": self.password_hash,
            "plan": self.plan,
            "historial_peso": self.historial_peso,
            "comidas": self.comidas
        }

    # -----------------------------
    # 🔄 DESERIALIZACIÓN
    # -----------------------------
    @staticmethod
    def from_dict(data):
        return Usuario(
            data["nombre"],
            data["edad"],
            data["altura"],
            data["peso"],
            data["genero"],
            data["objetivo"],
            password=None,
            plan=data.get("plan"),
            password_hash=data.get("password_hash"),
            historial_peso=data.get("historial_peso"),
            comidas=data.get("comidas", [])
        )