import sqlite3

DB_NAME = "fitness.db"


# -----------------------------------
# CONEXIÓN
# -----------------------------------
def get_connection():

    conn = sqlite3.connect(DB_NAME)

    conn.row_factory = sqlite3.Row

    return conn


# -----------------------------------
# CREAR TABLAS
# -----------------------------------
def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    # ===================================
    # TABLA USUARIOS
    # ===================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        nombre TEXT UNIQUE NOT NULL,

        correo TEXT UNIQUE,

        password TEXT NOT NULL,

        rol TEXT DEFAULT 'user',

        edad INTEGER,

        altura REAL,

        peso REAL,

        genero TEXT,

        objetivo TEXT
    )
    """)

    # ===================================
    # TABLA COMIDAS
    # ===================================
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS comidas (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        usuario TEXT,

        nombre TEXT,

        calorias INTEGER,

        proteinas INTEGER,

        carbohidratos INTEGER,

        grasas INTEGER
    )
    """)

    # ===================================
    # ADMIN POR DEFECTO
    # ===================================
    cursor.execute("""
    INSERT OR IGNORE INTO usuarios (

        nombre,
        correo,
        password,
        rol

    ) VALUES (?, ?, ?, ?)
    """, (

        "admin",
        "admin@aestheticforce.com",
        "admin123",
        "admin"
    ))

    conn.commit()

    conn.close()