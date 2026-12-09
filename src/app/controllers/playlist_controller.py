"""Controlador de las playlists: crear una y agregarle canciones."""
from flask import Blueprint, flash, redirect, request, url_for

from src.app.models.reproductor import Reproductor

playlist_bp = Blueprint("playlist", __name__)


@playlist_bp.route("/playlist/crear", methods=["POST"])
def crear():
    """Crea una playlist con el nombre que escribió el usuario."""
    try:
        playlist = Reproductor.obtener().crear_playlist(request.form.get("nombre", ""))
        flash(f"Se creó la playlist {playlist.nombre}.", "exito")
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("inicio.inicio"))


@playlist_bp.route("/playlist/agregar", methods=["POST"])
def agregar():
    """Agrega una canción a la playlist escogida."""
    id_playlist = request.form.get("id_playlist", type=int)
    id_cancion = request.form.get("id_cancion", type=int)
    try:
        Reproductor.obtener().agregar_a_playlist(id_playlist, id_cancion)
        flash("La canción se agregó a la playlist.", "exito")
    except ValueError as error:
        flash(str(error), "error")
    return redirect(url_for("inicio.inicio"))
