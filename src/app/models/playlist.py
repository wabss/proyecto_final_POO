"""modelo que representa una playlist."""
class Playlist:
    """clase que representa una playlist"""
    def __init__(self, id_playlist: int, nombre: str, canciones: list):
        self._id = id_playlist
        self._nombre = nombre
        self._canciones = canciones

    @property
    def id(self) -> int:
        """devuelve el id de la playlist"""
        return self._id

    @property
    def nombre(self) -> str:
        """devuelve el nombre de la playlist"""
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        """establece un nuevo nombre para la playlist"""
        self._nombre = nuevo_nombre

    @property
    def canciones(self) -> list:
        """devuelve la lista de canciones de la playlist"""
        return self._canciones

    def agregar_cancion(self, cancion: object):
        """agrega una canción a la playlist"""
        self._canciones.append(cancion)

    def eliminar_cancion(self, cancion: object):
        """elimina una canción de la playlist"""
        self._canciones.remove(cancion)

    def __len__(self):
        """devuelve la cantidad de canciones en la playlist"""
        return len(self._canciones)    