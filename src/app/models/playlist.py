"""Modulo que representa una playlist."""

class Playlist:
    """Clase que representa una playlist."""

    def __init__(self, id_playlist: int, nombre: str, canciones: list):
        self._id = id_playlist
        self._nombre = nombre
        self._canciones = canciones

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
        """Establece un nuevo nombre para la playlist."""
        if not nuevo_nombre or not nuevo_nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = nuevo_nombre.strip()

    @property
    def canciones(self) -> list:
        """Devuelve la lista de canciones de la playlist."""
        return self._canciones

    def agregar_cancion(self, cancion: object):
        """Agrega una canción a la playlist."""
        self._canciones.append(cancion)

    def eliminar_cancion(self, cancion: object):
        """Elimina una canción de la playlist."""
        self._canciones.remove(cancion)

    def __len__(self) -> int:
        """Devuelve la cantidad de canciones de la playlist."""
        return len(self._canciones)

    def to_dict(self) -> dict:
        """Convierte la playlist en un diccionario."""
        return {
            "id": self._id,
            "nombre": self._nombre,
            "canciones": self._canciones
        }
