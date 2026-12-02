"""Interfaz (contrato) para la persistencia de información."""
from abc import ABC, abstractmethod


class InterfazPersistencia(ABC):
    """Contrato que debe cumplir cualquier clase que guarde los datos.

    En Python una interfaz se representa con una clase abstracta (ABC)
    cuyos métodos son todos abstractos.
    """

    @abstractmethod
    def guardar(self, directores, peliculas, usuarios, resenas):
        """Guarda las listas de objetos del sistema."""

    @abstractmethod
    def cargar(self):
        """Lee la información guardada. Devuelve None si no hay datos previos."""
