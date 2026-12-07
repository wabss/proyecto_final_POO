"""Modulo para el controlador de las playlist"""

from flask import Blueprint, request, jsonify
from src.app.models.playlist import Playlist
#from src.app.models.cancion import Cancion

playlist_bp = Blueprint("playlist", __name__)

_playlists = {}
_canciones = {}

def cargar_canciones(canciones):
    """Carga las canciones disponibles en el catálogo."""

    for cancion in canciones:
        _canciones[cancion.id] = cancion

@playlist_bp.route("/playlist/crear", methods=["POST"])
def crear():
    """Crea una nueva playlist."""

    datos = request.get_json(silent=True) or request.form

    nombre = datos.get("nombre")

    if not nombre or not nombre.strip():
        return jsonify({"error": "El nombre de la playlist es obligatorio."}), 400

    nuevo_id = max(_playlists.keys(), default=0) + 1

    playlist = Playlist(nuevo_id, nombre.strip(), [])

    _playlists[playlist.id] = playlist

    return jsonify({
        "mensaje": "Playlist creada correctamente.",
        "playlist": {
            "id": playlist.id,
            "nombre": playlist.nombre,
            "canciones": []
        }
    }), 201

@playlist_bp.route("/playlist/agregar", methods=["POST"])
def agregar():
    """Agrega una canción a una playlist."""

    datos = request.get_json(silent=True) or request.form

    id_playlist = datos.get("id_playlist")
    id_cancion = datos.get("id_cancion")

    try:
        id_playlist = int(id_playlist)
        id_cancion = int(id_cancion)
    except (ValueError, TypeError):
        return jsonify({"error": "Los identificadores deben ser números enteros."}), 400

    if id_playlist not in _playlists:
        return jsonify({"error": "La playlist no existe."}), 404

    if id_cancion not in _canciones:
        return jsonify({"error": "La canción no existe."}), 404

    playlist = _playlists[id_playlist]
    cancion = _canciones[id_cancion]

    playlist.agregar_cancion(cancion)

    return jsonify({
        "mensaje": "Canción agregada correctamente.",
        "playlist": {
            "id": playlist.id,
            "nombre": playlist.nombre,
            "canciones": [
                {
                    "id": c.id,
                    "titulo": c.titulo,
                    "artista": str(c),
                    "archivo": c.archivo
                }
                for c in playlist.canciones
            ]
        }
    }), 200
