"""Modulo del controlador de inicio de la página"""

from flask import Blueprint

inicio_bp = Blueprint("inicio", __name__)

@inicio_bp.route("/", methods=["GET"])
def inicio() -> str:
    """Genera un mensaje al iniciar la pagina"""
    return "Bienvenido al reproductor de música"
