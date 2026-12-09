"""Pruebas de las clases del modelo."""
import os
import shutil
import tempfile
import unittest

from src.app.models.cancion import Cancion
from src.app.models.fabrica_modos import FabricaModos
from src.app.models.modos_reproduccion import ModoAleatorio, ModoNormal, ModoReproduccion
from src.app.models.playlist import Playlist
from src.app.models.reproductor import CARPETA_DATOS, Reproductor


class PruebasCancionYPlaylist(unittest.TestCase):
    """Pruebas de Cancion y Playlist."""

    def test_cancion(self):
        """El título no puede estar vacío y str() muestra título y artista."""
        with self.assertRaises(ValueError):
            Cancion(1, "   ", "Artista", "a.mp3")
        cancion = Cancion(1, "California", "Los Vaguens", "california.mp3")
        self.assertEqual(str(cancion), "California - Los Vaguens")

    def test_playlist(self):
        """No deja repetir canciones, len() las cuenta y el nombre se valida."""
        playlist = Playlist(1, "Favoritas")
        cancion = Cancion(2, "Mortadelo", "KASCA", "mortadelo.mp3")
        playlist.agregar(cancion)
        with self.assertRaises(ValueError):
            playlist.agregar(cancion)
        self.assertEqual(len(playlist), 1)
        with self.assertRaises(ValueError):
            Playlist(2, "")
        with self.assertRaises(ValueError):
            Playlist(2, "x" * 31)


class PruebasReproductor(unittest.TestCase):
    """Pruebas del reproductor y de los patrones."""

    def setUp(self):
        """Copia los JSON a una carpeta temporal para no dañar los datos reales."""
        self.carpeta = tempfile.mkdtemp()
        for nombre in ("canciones.json", "playlists.json"):
            shutil.copy(os.path.join(CARPETA_DATOS, nombre), self.carpeta)
        Reproductor._instancia = None
        self.reproductor = Reproductor(self.carpeta)

    def tearDown(self):
        """Borra la carpeta temporal."""
        Reproductor._instancia = None
        shutil.rmtree(self.carpeta)

    def test_singleton(self):
        """obtener() devuelve siempre el mismo reproductor y no deja crear otro."""
        Reproductor._instancia = self.reproductor
        self.assertIs(Reproductor.obtener(), Reproductor.obtener())
        with self.assertRaises(RuntimeError):
            Reproductor(self.carpeta)

    def test_modo_normal(self):
        """En orden: después de la última vuelve a la primera."""
        self.reproductor.reproducir(2, 2)
        self.reproductor.siguiente()
        self.assertEqual(self.reproductor.actual.titulo, "California")
        self.reproductor.siguiente()
        self.assertEqual(self.reproductor.actual.titulo, "Mortadelo")

    def test_modo_aleatorio(self):
        """Al azar nunca repite la canción que está sonando."""
        self.reproductor.modo = FabricaModos.crear("aleatorio")
        self.reproductor.reproducir(1)
        for _ in range(20):
            antes = self.reproductor.actual
            self.reproductor.siguiente()
            self.assertIsNot(self.reproductor.actual, antes)

    def test_fabrica(self):
        """La fábrica crea los dos modos y rechaza uno que no existe."""
        self.assertIsInstance(FabricaModos.crear("normal"), ModoNormal)
        self.assertIsInstance(FabricaModos.crear("aleatorio"), ModoAleatorio)
        with self.assertRaises(ValueError):
            FabricaModos.crear("rapido")

    def test_errores(self):
        """Modo que no es modo, siguiente sin canción y clase abstracta."""
        with self.assertRaises(ValueError):
            self.reproductor.modo = "aleatorio"
        with self.assertRaises(ValueError):
            self.reproductor.siguiente()
        with self.assertRaises(TypeError):
            ModoReproduccion("Otro")

    def test_playlist_queda_guardada(self):
        """Una playlist nueva sigue ahí al volver a abrir el reproductor."""
        playlist = self.reproductor.crear_playlist("Gym")
        self.reproductor.agregar_a_playlist(playlist.id, 2)
        with self.assertRaises(ValueError):
            self.reproductor.agregar_a_playlist(playlist.id, 2)
        Reproductor._instancia = None
        otro = Reproductor(self.carpeta)
        self.assertEqual(otro.playlists()[-1].nombre, "Gym")
        self.assertEqual(len(otro.playlists()[-1]), 1)


if __name__ == "__main__":
    unittest.main()
