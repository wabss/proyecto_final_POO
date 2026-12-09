"""Controlador de la página de inicio."""
from flask import Blueprint, render_template

from src.app.models.reproductor import Reproductor

inicio_bp = Blueprint("inicio", __name__)


@inicio_bp.route("/")
def inicio():
    """Muestra el reproductor, las canciones y las playlists."""
    reproductor = Reproductor.obtener()
    return render_template(
        "inicio.html",
        canciones=reproductor.canciones(),
        playlists=reproductor.playlists(),
        actual=reproductor.actual,
        modo=reproductor.modo.nombre,
    )
