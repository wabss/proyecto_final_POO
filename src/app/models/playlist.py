"""Modelo que representa una playlist."""


class Playlist:
    """Una lista de canciones con nombre. No deja repetir canciones."""

    def __init__(self, id_playlist: int, nombre: str):
        """Crea la playlist vacía."""
        self._id = id_playlist
        self.nombre = nombre
        self.__canciones = []

    @property
    def id(self) -> int:
        """Devuelve el id de la playlist."""
        return self._id

    @property
    def nombre(self) -> str:
        """Devuelve el nombre de la playlist."""
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        """Cambia el nombre. Debe tener entre 1 y 30 letras."""
        if not nuevo_nombre or not nuevo_nombre.strip():
            raise ValueError("El nombre de la playlist no puede estar vacío.")
        if len(nuevo_nombre.strip()) > 30:
            raise ValueError("El nombre de la playlist puede tener máximo 30 letras.")
        self._nombre = nuevo_nombre.strip()

    def canciones(self) -> list:
        """Devuelve una copia de la lista de canciones."""
        return list(self.__canciones)

    def agregar(self, cancion):
        """Agrega una canción al final si todavía no está."""
        if cancion in self.__canciones:
            raise ValueError(f"{cancion} ya está en la playlist {self._nombre}.")
        self.__canciones.append(cancion)

    def __len__(self) -> int:
        """Devuelve cuántas canciones tiene la playlist."""
        return len(self.__canciones)
