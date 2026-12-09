"""Modos de reproducción (patrón Strategy)."""
import random
from abc import ABC, abstractmethod


class ModoReproduccion(ABC):
    """Clase abstracta para los modos de reproducción."""

    def __init__(self, nombre):
        """Guarda el nombre del modo."""
        self._nombre = nombre

    @property
    def nombre(self):
        """Nombre del modo, por ejemplo Normal."""
        return self._nombre

    @abstractmethod
    def siguiente_indice(self, indice_actual, total):
        """Devuelve la posición de la canción que sigue."""


class ModoNormal(ModoReproduccion):
    """Las canciones suenan en orden."""

    def siguiente_indice(self, indice_actual, total):
        """La que sigue en la lista. Después de la última vuelve a la primera."""
        return (indice_actual + 1) % total


class ModoAleatorio(ModoReproduccion):
    """Escoge al azar una canción distinta a la actual."""

    def siguiente_indice(self, indice_actual, total):
        """Una posición al azar que no sea la actual."""
        if total <= 1:
            return indice_actual
        opciones = []
        for indice in range(total):
            if indice != indice_actual:
                opciones.append(indice)
        return random.choice(opciones)
