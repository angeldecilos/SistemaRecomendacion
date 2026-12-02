"""Clase Pelicula."""
from datetime import date

from modelo.director import Director
from modelo.excepciones import DatoInvalidoError
from modelo.resena import Resena


class Pelicula:
    """Película del catálogo. Tiene un director y varias reseñas."""

    _contador = 0

    def __init__(self, titulo, genero, duracion, anio, sinopsis, director):
        self.titulo = titulo
        self.genero = genero
        self.duracion = duracion
        self.anio = anio
        self.sinopsis = sinopsis
        if not isinstance(director, Director):
            raise DatoInvalidoError("La película debe tener un director válido.")
        self._director = director
        self._resenas = []
        Pelicula._contador += 1
        self._id = f"P{Pelicula._contador:03d}"
        director.agregar_pelicula(self)   # asociación bidireccional

    # ---------- Encapsulamiento ----------
    @property
    def id(self):
        return self._id

    def restaurar_id(self, identificador):
        """Reasigna el identificador guardado y ajusta el contador de la clase."""
        self._id = identificador
        try:
            numero = int(identificador[1:])
        except (ValueError, TypeError):
            raise DatoInvalidoError(f"Identificador inválido: {identificador!r}")
        type(self)._contador = max(type(self)._contador, numero)

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise DatoInvalidoError("El título no puede estar vacío.")
        self._titulo = valor.strip()

    @property
    def genero(self):
        return self._genero

    @genero.setter
    def genero(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 3:
            raise DatoInvalidoError("El género debe tener al menos 3 caracteres.")
        # Se normaliza para que "terror" y "Terror" cuenten como el mismo género
        self._genero = valor.strip().title()

    @property
    def duracion(self):
        return self._duracion

    @duracion.setter
    def duracion(self, valor):
        try:
            minutos = int(valor)
        except (TypeError, ValueError):
            raise DatoInvalidoError("La duración debe ser un número entero (minutos).")
        if not 1 <= minutos <= 600:
            raise DatoInvalidoError("La duración debe estar entre 1 y 600 minutos.")
        self._duracion = minutos

    @property
    def anio(self):
        return self._anio

    @anio.setter
    def anio(self, valor):
        try:
            anio = int(valor)
        except (TypeError, ValueError):
            raise DatoInvalidoError("El año debe ser un número entero.")
        maximo = date.today().year + 5
        if not 1888 <= anio <= maximo:
            raise DatoInvalidoError(f"El año debe estar entre 1888 y {maximo}.")
        self._anio = anio

    @property
    def sinopsis(self):
        return self._sinopsis

    @sinopsis.setter
    def sinopsis(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 5:
            raise DatoInvalidoError("La sinopsis debe tener al menos 5 caracteres.")
        self._sinopsis = valor.strip()

    @property
    def director(self):
        return self._director

    @property
    def resenas(self):
        return list(self._resenas)

    # ---------- Comportamiento ----------
    def agregar_resena(self, resena):
        if not isinstance(resena, Resena):
            raise DatoInvalidoError("Solo se pueden agregar objetos de tipo Reseña.")
        self._resenas.append(resena)

    def ha_sido_resenada_por(self, usuario):
        return any(r.usuario is usuario for r in self._resenas)

    def promedio_calificacion(self):
        if not self._resenas:
            return 0.0
        return sum(r.calificacion for r in self._resenas) / len(self._resenas)

    def mostrar_resenas(self):
        print(f"Reseñas de «{self._titulo}»:")
        if not self._resenas:
            print("  (aún no tiene reseñas)")
        for r in self._resenas:
            r.mostrar_informacion()

    def mostrar_informacion(self):
        promedio = (f"{self.promedio_calificacion():.1f}/5 "
                    f"({len(self._resenas)} reseña(s))"
                    if self._resenas else "sin calificaciones")
        print(f"[{self._id}] {self._titulo} ({self._anio}) - {self._genero}")
        print(f"     Director: {self._director.nombre} | Duración: {self._duracion} min "
              f"| Calificación: {promedio}")
        print(f"     Sinopsis: {self._sinopsis}")

    def __str__(self):
        return f"{self._titulo} ({self._anio}) [{self._genero}]"

    def a_diccionario(self):
        return {
            "id": self._id,
            "titulo": self._titulo,
            "genero": self._genero,
            "duracion": self._duracion,
            "anio": self._anio,
            "sinopsis": self._sinopsis,
            "id_director": self._director.id,
        }
