"""Modelo que representa una canción."""

class Cancion:
    """Clase que representa una canción con sus atributos y métodos."""
    def __init__(self, id_cancion: int, titulo: str, artista: str, archivo: str):
        self._id = id_cancion
        self._titulo = titulo
        self._artista = artista
        self._archivo = archivo

    @property
    def id(self) -> int:
        """Devuelve el ID de la canción."""
        return self._id

    @property
    def titulo(self) -> str:
        """Devuelve el título de la canción."""
        return self._titulo

    @property
    def artista(self) -> str:
        """Devuelve el artista de la canción"""
        return self._artista

    @property
    def archivo(self) -> str:
        """Devuelve el archivo de la canción."""
        return self._archivo

    def __str__(self):
        return f"{self._titulo} - {self._artista}"
