"""Modulo para la clase Usuario"""

class Usuario:
    """Clase del Usuario"""

    def __init__(self, nombre: str, edad: int, email: str, contrasena: str):
        self.__nombre = nombre
        self.__edad = edad
        self._email = email
        self._contrasena = contrasena

    @property
    def nombre(self) -> str:
        """Retorna el nombre del usuario"""
        return self.__nombre

    @property
    def edad(self) -> str:
        """Retorna el edad del usuario"""
        return self.__edad

    @property
    def email(self) -> str:
        """Retorna el email del usuario"""
        return self._email

    @email.setter
    def email(self, nuevo_email: str) -> None:
        """Permite cambiar el email del usuario"""
        self._email = nuevo_email

    @property
    def contrasena(self) -> str:
        """Retorna el contrasena del usuario"""
        return self._contrasena

    @contrasena.setter
    def contrasena(self, nuevo_contrasena: str) -> None:
        """Permite cambiar la contraseña del usuario"""
        self._contrasena = nuevo_contrasena
