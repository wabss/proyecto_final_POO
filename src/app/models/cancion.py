"""Modelo que representa una canción."""


class Cancion:
    """Una canción con su título, su artista y su archivo de audio."""

    def __init__(self, id_cancion: int, titulo: str, artista: str, archivo: str):
        """Crea la canción con sus datos."""
        self._id = id_cancion
        self.titulo = titulo
        self._artista = artista
        self._archivo = archivo

    @property
    def id(self) -> int:
        """Devuelve el id de la canción."""
        return self._id

    @property
    def titulo(self) -> str:
        """Devuelve el título de la canción."""
        return self._titulo

    @titulo.setter
    def titulo(self, nuevo_titulo: str):
        """Cambia el título. No puede quedar vacío."""
        if not nuevo_titulo or not nuevo_titulo.strip():
            raise ValueError("El título de la canción no puede estar vacío.")
        self._titulo = nuevo_titulo.strip()

    @property
    def archivo(self) -> str:
        """Devuelve el nombre del archivo mp3."""
        return self._archivo

    def __str__(self):
        """Muestra la canción como título - artista."""
        return f"{self._titulo} - {self._artista}"
