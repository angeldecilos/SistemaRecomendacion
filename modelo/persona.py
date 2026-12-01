"""Clase abstracta Persona: base de Usuario y Director."""
from abc import ABC, abstractmethod

from modelo.excepciones import DatoInvalidoError


class Persona(ABC):
    """Clase abstracta que representa a una persona del sistema.

    Define los atributos comunes (nombre) y obliga a las clases derivadas
    a implementar los métodos abstractos ``descripcion`` y
    ``mostrar_informacion`` (polimorfismo).
    """

    def __init__(self, nombre):
        self.nombre = nombre  # pasa por el setter (validación)

    # ---------- Encapsulamiento ----------
    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise DatoInvalidoError(
                "El nombre debe ser un texto de al menos 2 caracteres.")
        self._nombre = valor.strip()

    # ---------- Métodos abstractos ----------
    @abstractmethod
    def descripcion(self):
        """Devuelve una descripción corta (una línea) de la persona."""

    @abstractmethod
    def mostrar_informacion(self):
        """Imprime la información completa de la persona."""

    def __str__(self):
        return self.descripcion()
