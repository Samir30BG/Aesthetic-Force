from flask import Flask, request, jsonify
from flask_cors import CORS
from ia_service import generar_respuesta

from database import (
    get_connection,
    create_tables
)

app = Flask(__name__)
CORS(app)

create_tables()


# ===================================
# REGISTER
# ===================================
@app.route("/register", methods=["POST"])
def register():

    data = request.json

    nombre = data.get("nombre")
    password = data.get("password")
    edad = data.get("edad")
    altura = data.get("altura")
    peso = data.get("peso")
    genero = data.get("genero")
    objetivo = data.get("objetivo")

    conn = get_connection()
    cursor = conn.cursor()

    # -----------------------------------
    # VERIFICAR SI EXISTE
    # -----------------------------------
    cursor.execute(
        """
        SELECT * FROM usuarios
        WHERE nombre=?
        """,
        (nombre,)
    )

    existe = cursor.fetchone()

    if existe:

        conn.close()

        return jsonify({
            "success": False,
            "message": "Usuario ya existe"
        })

    # -----------------------------------
    # INSERTAR USUARIO
    # -----------------------------------
    cursor.execute("""
        INSERT INTO usuarios
        (
            nombre,
            password,
            edad,
            altura,
            peso,
            genero,
            objetivo,
            rol
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        nombre,
        password,
        edad,
        altura,
        peso,
        genero,
        objetivo,
        "user"
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Usuario registrado"
    })


# ===================================
# LOGIN
# ===================================
@app.route("/login", methods=["POST"])
def login():

    data = request.json

    nombre = data.get("nombre")
    password = data.get("password")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM usuarios
        WHERE nombre=? AND password=?
    """, (
        nombre,
        password
    ))

    user = cursor.fetchone()

    conn.close()

    if user:

        return jsonify({
            "success": True,

            "user": {

                "id": user["id"],
                "nombre": user["nombre"],
                "edad": user["edad"],
                "altura": user["altura"],
                "peso": user["peso"],
                "genero": user["genero"],
                "objetivo": user["objetivo"],
                "rol": user["rol"]
            }
        })

    return jsonify({
        "success": False,
        "message": "Credenciales incorrectas"
    })


# ===================================
# OBTENER TODOS LOS USUARIOS
# ===================================
@app.route("/users", methods=["GET"])
def get_users():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM usuarios
        ORDER BY id DESC
    """)

    users = cursor.fetchall()

    conn.close()

    resultado = []

    for user in users:

        resultado.append({

            "id": user["id"],
            "nombre": user["nombre"],
            "password": user["password"],
            "edad": user["edad"],
            "altura": user["altura"],
            "peso": user["peso"],
            "genero": user["genero"],
            "objetivo": user["objetivo"],
            "rol": user["rol"]
        })

    return jsonify(resultado)


# ===================================
# OBTENER UN USUARIO
# ===================================
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM usuarios
        WHERE id=?
    """, (user_id,))

    user = cursor.fetchone()

    conn.close()

    if not user:

        return jsonify({
            "success": False,
            "message": "Usuario no encontrado"
        })

    return jsonify({

        "id": user["id"],
        "nombre": user["nombre"],
        "password": user["password"],
        "edad": user["edad"],
        "altura": user["altura"],
        "peso": user["peso"],
        "genero": user["genero"],
        "objetivo": user["objetivo"],
        "rol": user["rol"]
    })


# ===================================
# CREAR USUARIO ADMIN CRUD
# ===================================
@app.route("/users", methods=["POST"])
def create_user():

    data = request.json

    conn = get_connection()
    cursor = conn.cursor()

    # -----------------------------------
    # VALIDAR NOMBRE
    # -----------------------------------
    cursor.execute("""
        SELECT * FROM usuarios
        WHERE nombre=?
    """, (data["nombre"],))

    existe = cursor.fetchone()

    if existe:

        conn.close()

        return jsonify({
            "success": False,
            "message": "El usuario ya existe"
        })

    # -----------------------------------
    # INSERTAR
    # -----------------------------------
    cursor.execute("""
        INSERT INTO usuarios
        (
            nombre,
            password,
            edad,
            altura,
            peso,
            genero,
            objetivo,
            rol
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        data["nombre"],
        data["password"],
        data.get("edad"),
        data.get("altura"),
        data.get("peso"),
        data.get("genero"),
        data.get("objetivo"),
        data.get("rol", "user")
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Usuario creado"
    })


# ===================================
# ACTUALIZAR USUARIO
# ===================================
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):

    data = request.json

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE usuarios
        SET
            nombre=?,
            password=?,
            edad=?,
            altura=?,
            peso=?,
            genero=?,
            objetivo=?,
            rol=?
        WHERE id=?
    """, (

        data["nombre"],
        data["password"],
        data.get("edad"),
        data.get("altura"),
        data.get("peso"),
        data.get("genero"),
        data.get("objetivo"),
        data.get("rol", "user"),
        user_id
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Usuario actualizado"
    })


# ===================================
# ELIMINAR USUARIO
# ===================================
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM usuarios
        WHERE id=?
    """, (user_id,))

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Usuario eliminado"
    })


# ===================================
# AGREGAR COMIDA
# ===================================
@app.route("/add_food", methods=["POST"])
def add_food():

    data = request.json

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO comidas
        (
            usuario,
            nombre,
            calorias,
            proteinas,
            carbohidratos,
            grasas
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (

        data["usuario"],
        data["nombre"],
        data["calorias"],
        data["proteinas"],
        data["carbohidratos"],
        data["grasas"]
    ))

    conn.commit()
    conn.close()

    return jsonify({
        "success": True
    })


# ===================================
# OBTENER COMIDAS
# ===================================
@app.route("/foods/<usuario>", methods=["GET"])
def get_foods(usuario):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM comidas
        WHERE usuario=?
    """, (usuario,))

    comidas = cursor.fetchall()

    conn.close()

    resultado = []

    for c in comidas:

        resultado.append({

            "id": c["id"],
            "nombre": c["nombre"],
            "calorias": c["calorias"],
            "proteinas": c["proteinas"],
            "carbohidratos": c["carbohidratos"],
            "grasas": c["grasas"]
        })

    return jsonify(resultado)

# -----------------------------------
# CHAT IA
# -----------------------------------
@app.route("/chat", methods=["POST"])
def chat():

    data = request.json

    mensaje = data.get("mensaje")
    usuario = data.get("usuario")

    try:

        respuesta = generar_respuesta(
            mensaje,
            usuario
        )

        return jsonify({
            "success": True,
            "response": respuesta
        })

    except Exception as ex:

        return jsonify({
            "success": False,
            "message": str(ex)
        })


# ===================================
# RUN
# ===================================
if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )