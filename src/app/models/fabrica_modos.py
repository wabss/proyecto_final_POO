"""Fábrica de modos de reproducción (patrón Factory)."""
from src.app.models.modos_reproduccion import ModoAleatorio, ModoNormal


class FabricaModos:
    """Crea el modo de reproducción que corresponde a un nombre."""

    @staticmethod
    def crear(nombre):
        """Devuelve un ModoNormal o un ModoAleatorio según el nombre."""
        if nombre == "normal":
            return ModoNormal("Normal")
        if nombre == "aleatorio":
            return ModoAleatorio("Aleatorio")
        raise ValueError(f"El modo {nombre} no existe.")
