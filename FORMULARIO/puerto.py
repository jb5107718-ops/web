import os
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename 
from db import init_db, guardar_usuario, obtener_usuarios

# === CONFIGURACIÓN DE LA APLICACIÓN ===
app = Flask(__name__)

app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

CARPETA_SUBIDAS = os.path.join("static", "fotos_ine")
app.config["UPLOAD_FOLDER_INE"] = CARPETA_SUBIDAS

EXTENSIONES_PERMITIDAS = {"png", "jpg", "jpeg", "pdf"}

def archivo_permitido(filename):
    return "." in filename and filename.rsplit(".", 1)[-1].lower() in EXTENSIONES_PERMITIDAS

if not os.path.exists(CARPETA_SUBIDAS):
    os.makedirs(CARPETA_SUBIDAS)

init_db()

# === RUTAS PRINCIPALES ===
@app.route("/")
def home():
    return render_template("index.html")


@app.route("/formulario")
def mostrar_formulario():
    return render_template("from.html")

@app.route("/his")
def mostrar_historial():
    return render_template("his.html")

@app.route("/login", methods=["POST"])
def login():
    nombre = request.form.get("nombre")
    telefono = request.form.get("telefono")
    email = request.form.get("email")
    RFC = request.form.get("RFC") 
    CURP = request.form.get("CURP")

#-----CREACION DE LA CONECCION DEL GUARDADO DE IIMAGENES Y ESPECIFICACION DEL CONTENIDO-----#

    ine_archivo = request.files.get("INE")
    nombre_ine_db = None

    if ine_archivo and ine_archivo.filename != '':
        if not archivo_permitido(ine_archivo.filename):
            return "Error: Formato de INE no permitido", 400
        nombre_seguro_ine = secure_filename(ine_archivo.filename)
        ruta_ine = os.path.join(app.config["UPLOAD_FOLDER_INE"], nombre_seguro_ine)
        ine_archivo.save(ruta_ine)
        nombre_ine_db = nombre_seguro_ine

    neg_archivo = request.files.get("NEG")
    nombre_neg_db = None

    if neg_archivo and neg_archivo.filename != '':
        if not archivo_permitido(neg_archivo.filename):
            return "Error: Formato de foto de negocio no permitido", 400
        nombre_seguro_neg = secure_filename(neg_archivo.filename)
        ruta_neg = os.path.join(app.config["UPLOAD_FOLDER_INE"], nombre_seguro_neg)
        neg_archivo.save(ruta_neg)
        nombre_neg_db = nombre_seguro_neg

#----PARAMETROS DE LA DB-----#

    NOM_NEG = request.form.get("NOM_NEG")
    UBI = request.form.get("UBI")
    dedicacion = request.form.get("dedicacion")
    NUM_EMP = request.form.get("NUM_EMP")
    Descripcion_NEG = request.form.get("Descripcion_NEG")
    
    guardar_usuario(
        nombre, telefono, email, RFC, CURP, 
        nombre_ine_db, nombre_neg_db, NOM_NEG, UBI,
        dedicacion, NUM_EMP, Descripcion_NEG
    )
    
    return f"afiliado <b>{nombre}</b> guardado con éxito en la BD! <br><br><a href='/usuarios'>Ver todos los usuarios</a>"

@app.route("/usuarios")
def ver_usuarios():
    lista = obtener_usuarios()
    return render_template("usuarios.html", usuarios=lista)

#----------MANEJO DE ERRORES---------#

@app.errorhandler(404)
def pagina_no_encontrada(e):
    return "<h1> Pagina no encontrada (404)</h1>"

@app.errorhandler(500)
def error_cervidor(e):
    return "<h1> Error del cervidor (500)</h1>"

#-------INICIO DEL CERCIDOR----------#

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)