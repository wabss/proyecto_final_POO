"""Controlador del reproductor: reproducir, siguiente y cambiar el modo."""
from flask import Blueprint, flash, redirect, request, url_for

from src.app.models.fabrica_modos import FabricaModos
from src.app.models.reproductor import Reproductor

reproductor_bp = Blueprint("reproductor", __name__)


@reproductor_bp.route("/reproducir", methods=["POST"])
def reproducir():
    """Hace sonar la canción escogida, sola o desde una playlist."""
    id_cancion = request.form.get("id_cancion", type=int)
    id_playlist = request.form.get("id_playlist", type=int)
    try:
        Reproductor.obtener().reproducir(id_cancion, id_playlist)
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("inicio.inicio"))


@reproductor_bp.route("/siguiente", methods=["POST"])
def siguiente():
    """Pasa a la siguiente canción según el modo."""
    try:
        Reproductor.obtener().siguiente()
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("inicio.inicio"))


@reproductor_bp.route("/modo/<nombre>", methods=["POST"])
def cambiar_modo(nombre):
    """Cambia el modo de reproducción con la fábrica de modos."""
    try:
        Reproductor.obtener().modo = FabricaModos.crear(nombre)
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("inicio.inicio"))
