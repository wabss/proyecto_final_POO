"""Controlador para la gestión de usuarios."""

from flask import Blueprint, request, jsonify
from src.app.models.usuario import Usuario

usuarios_bp = Blueprint("usuarios", __name__)

# Almacenamiento temporal de usuarios
_usuarios = {}

def obtener_siguiente_id():
    """Genera el siguiente ID disponible."""
    if _usuarios:
        return max(_usuarios.keys()) + 1
    return 1

@usuarios_bp.route("/crear", methods=["POST"])
def crear_usuario():
    """Registra un nuevo usuario."""

    datos = request.get_json(silent=True) or request.form

    nombre = datos.get("nombre")
    edad = datos.get("edad")
    email = datos.get("email")
    contrasena = datos.get("contrasena")

    if not all([nombre, edad, email, contrasena]):
        return jsonify({"error": "Todos los campos son obligatorios."}), 400

    try:
        edad = int(edad)
    except (ValueError, TypeError):
        return jsonify({"error": "La edad debe ser un número entero."}), 400

    if edad <= 0:
        return jsonify({"error": "La edad debe ser mayor que cero."}), 400

    for usuario in _usuarios.values():
        if usuario.email == email:
            return jsonify({"error": "Ya existe un usuario con ese correo."}), 409

    usuario = Usuario(nombre, edad, email, contrasena)
    id_usuario = obtener_siguiente_id()

    _usuarios[id_usuario] = usuario

    return jsonify({
        "mensaje": "Usuario creado correctamente.",
        "id": id_usuario,
        "nombre": usuario.nombre,
        "edad": usuario.edad,
        "email": usuario.email
    }), 201

@usuarios_bp.route("/consultar/<int:id_usuario>", methods=["GET"])
def consultar_usuario(id_usuario):
    """Consulta un usuario por su ID."""

    usuario = _usuarios.get(id_usuario)

    if usuario is None:
        return jsonify({"error": "El usuario no existe."}), 404

    return jsonify({
        "id": id_usuario,
        "nombre": usuario.nombre,
        "edad": usuario.edad,
        "email": usuario.email
    }), 200
