import sqlite3 

# === CONFIGURACIÓN DE LA BASE DE DATOS ===
DATABASE = "registro.db"

# === CONEXIÓN ===
def obtener_conexion():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

# === INICIALIZACIÓN DE LA TABLA ===
def init_db():
    conn = obtener_conexion()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT NOT NULL,
            email TEXT NOT NULL,
            RFC TEXT NOT NULL,
            CURP TEXT,
            INE TEXT,
            NEG TEXT,
            NOM_NEG TEXT,
            UBI TEXT,
            dedicacion TEXT NOT NULL,
            NUM_EMP TEXT NOT NULL,
            Descripcion_NEG TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# === GUARDAR REGISTRO ===
def guardar_usuario(nombre, telefono, email, RFC, CURP, INE, NEG, NOM_NEG, UBI, dedicacion, NUM_EMP, Descripcion_NEG):
    conn = obtener_conexion()
    cursor = conn.cursor()
    # CORRECCIÓN AQUÍ: Se cambió punto_venta por punto_de_venta al final de la lista de columnas
    cursor.execute(
        "INSERT INTO usuarios (nombre, telefono, email, RFC, CURP, INE, NEG, NOM_NEG, UBI, dedicacion, NUM_EMP, Descripcion_NEG) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (nombre, telefono, email, RFC, CURP, INE, NEG, NOM_NEG, UBI, dedicacion, NUM_EMP, Descripcion_NEG)
    )
    conn.commit()
    conn.close()

# === OBTENER REGISTROS ===
def obtener_usuarios():
    conn = obtener_conexion()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    registros = cursor.fetchall()
    conn.close()
    return registros