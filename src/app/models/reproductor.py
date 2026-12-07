import json
import os

from src.app.models.cancion import Cancion
from src.app.models.fabrica_modos import FabricaModos
from src.app.models.modos_reproduccion import ModoReproduccion
from src.app.models.playlist import Playlist

CARPETA_DATOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")


class Reproductor:
    """El  reproductor de la app. Tiene las canciones y las playlists."""
    _instancia = None

    @classmethod
    def obtener(cls):
        """Devuelve siempre el mismo reproductor (singleton)."""
        if cls._instancia is None:
            cls._instancia = cls()
        return cls._instancia
    
    def __init__(self, carpeta=CARPETA_DATOS):
        """Lee canciones.json y playlists.json."""
        if Reproductor._instancia is not None:
            raise RuntimeError("Ya existe un reproductor. Use Reproductor.obtener().")
        self._carpeta = carpeta
        self._cola = []
        self._indice = 0
        self._modo = FabricaModos.crear("normal")
        self.__canciones = {}
        self.__playlists = {}
        with open(os.path.join(carpeta, "canciones.json"), encoding="utf-8") as archivo:
            for datos in json.load(archivo):
                cancion = Cancion(datos["id"], datos["titulo"], datos["artista"], datos["archivo"])
                self.__canciones[cancion.id] = cancion
        with open(os.path.join(carpeta, "playlists.json"), encoding="utf-8") as archivo:
            for datos in json.load(archivo):
                playlist = Playlist(datos["id"], datos["nombre"])
                for id_cancion in datos["canciones"]:
                    playlist.agregar(self.__canciones[id_cancion])
                self.__playlists[playlist.id] = playlist

    def canciones(self):
        """Devuelve una lista con todas las canciones."""
        return list(self.__canciones.values())

    def playlists(self):
        """Devuelve una lista con todas las playlists."""
        return list(self.__playlists.values())

    @property
    def actual(self):
        """La canción que está sonando, o none si todavía no suena nada."""
        return self._cola[self._indice] if self._cola else None

    @property
    def modo(self):
        """Devuelve el modo de reproducción."""
        return self._modo

    @modo.setter
    def modo(self, valor):
        """Cambia el modo de reproduccion."""
        if not isinstance(valor, ModoReproduccion):
            raise ValueError("El modo debe ser un modo de reproducción.")
        self._modo = valor

    def crear_playlist(self, nombre):
        """Crea una playlist nueva, la guarda en el JSON y la devuelve."""
        ids_existentes = list(self.__playlists.keys())
        if ids_existentes:
            nuevo_id = max(ids_existentes) + 1
        else:
            nuevo_id = 1
        playlist = Playlist(nuevo_id, nombre)
        self.__playlists[playlist.id] = playlist
        self._guardar()
        return playlist

    def agregar_a_playlist(self, id_playlist, id_cancion):
        """Agrega una canción a una playlist y guarda. Lanza ValueError si algo no existe."""
        if id_playlist not in self.__playlists or id_cancion not in self.__canciones:
            raise ValueError("Esa playlist o esa canción no existe.")
        self.__playlists[id_playlist].agregar(self.__canciones[id_cancion])
        self._guardar()

    def reproducir(self, id_cancion, id_playlist=None):
        """Hace sonar una canción. La cola es la playlist (si se da) o todas las canciones."""
        if id_playlist is None:
            cola = self.canciones()
        elif id_playlist in self.__playlists:
            cola = self.__playlists[id_playlist].canciones()
        else:
            raise ValueError("Esa playlist no existe.")
        ids = [cancion.id for cancion in cola]
        if id_cancion not in ids:
            raise ValueError("Esa canción no está en la lista que se quiere reproducir.")
        self._cola = cola
        self._indice = ids.index(id_cancion)

    def siguiente(self):
        """Pasa a la canción que diga el modo actual."""
        if not self._cola:
            raise ValueError("Primero elige una canción para escuchar.")
        posicion_actual = self._indice                
        total = len(self._cola)                      
        modo = self._modo                           
        nueva_posicion = modo.siguiente_indice(posicion_actual, total)  
        self._indice = nueva_posicion 

    def _guardar(self):
        """Escribe las playlists en playlists.json (solo los ids de las canciones)."""
        datos = []
        for playlist in self.__playlists.values():
            ids_canciones = []
            for cancion in playlist.canciones():
                ids_canciones.append(cancion.id)
            ficha = {
                "id": playlist.id,
                "nombre": playlist.nombre,
                "canciones": ids_canciones,
            }
            datos.append(ficha)

        ruta = os.path.join(self._carpeta, "playlists.json")
        with open(ruta, "w", encoding="utf-8") as archivo:
            json.dump(datos, archivo, indent=4, ensure_ascii=False)