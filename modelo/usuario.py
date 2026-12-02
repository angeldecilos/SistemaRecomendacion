"""Clase Usuario (hereda de Persona)."""
import re
from collections import Counter

from modelo.excepciones import DatoInvalidoError, SinResenasError
from modelo.pelicula import Pelicula
from modelo.persona import Persona
from modelo.resena import Resena

_PATRON_CORREO = re.compile(r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$")


class Usuario(Persona):
    """Persona que usa la plataforma, escribe reseñas y recibe recomendaciones."""

    _contador = 0

    def __init__(self, nombre, correo):
        super().__init__(nombre)
        self.correo = correo
        self._resenas = []
        Usuario._contador += 1
        self._id = f"U{Usuario._contador:03d}"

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
    def correo(self):
        return self._correo

    @correo.setter
    def correo(self, valor):
        if not isinstance(valor, str) or not _PATRON_CORREO.match(valor.strip()):
            raise DatoInvalidoError(f"'{valor}' no es un correo electrónico válido.")
        self._correo = valor.strip().lower()

    @property
    def resenas(self):
        return list(self._resenas)

    # ---------- Reseñas ----------
    def escribir_resena(self, pelicula, calificacion, comentario):
        """Crea una reseña y la asocia con el usuario y con la película."""
        if not isinstance(pelicula, Pelicula):
            raise DatoInvalidoError("Debe elegir una película válida.")
        if pelicula.ha_sido_resenada_por(self):
            raise DatoInvalidoError(
                f"{self.nombre} ya reseñó «{pelicula.titulo}».")
        resena = Resena(calificacion, comentario, self, pelicula)
        self._resenas.append(resena)
        pelicula.agregar_resena(resena)
        return resena

    def consultar_historial(self):
        print(f"Historial de reseñas de {self.nombre}:")
        if not self._resenas:
            print("  (no ha escrito reseñas)")
        for r in self._resenas:
            r.mostrar_informacion()
        return self.resenas

    # ---------- Motor de recomendación (conteo de géneros) ----------
    def generos_de_interes(self):
        """Pasos 1 y 2: cuenta los géneros de las películas reseñadas.

        Devuelve una lista [(genero, frecuencia)] de mayor a menor frecuencia.
        """
        conteo = Counter(r.pelicula.genero for r in self._resenas)
        return conteo.most_common()

    def recibir_recomendaciones(self, catalogo):
        """Pasos 3 y 4: busca en el catálogo películas de los géneros de
        interés que el usuario aún no ha reseñado.

        Se ordenan por frecuencia del género y, en empate, por calificación
        promedio. Lanza SinResenasError si el usuario no tiene reseñas.
        """
        if not self._resenas:
            raise SinResenasError(
                "Necesitas registrar al menos una reseña para recibir recomendaciones.")
        frecuencias = dict(self.generos_de_interes())
        candidatas = [p for p in catalogo
                      if p.genero in frecuencias and not p.ha_sido_resenada_por(self)]
        candidatas.sort(key=lambda p: (-frecuencias[p.genero],
                                       -p.promedio_calificacion(),
                                       p.titulo))
        return candidatas

    # ---------- Polimorfismo: métodos sobrescritos ----------
    def descripcion(self):
        return f"Usuario: {self.nombre} <{self.correo}> - {len(self._resenas)} reseña(s)"

    def mostrar_informacion(self):
        print(f"[{self._id}] {self.descripcion()}")
        generos = self.generos_de_interes()
        if generos:
            texto = ", ".join(f"{g} ({n})" for g, n in generos)
            print(f"     Géneros de interés: {texto}")

    def a_diccionario(self):
        return {
            "id": self._id,
            "nombre": self.nombre,
            "correo": self.correo,
            "ids_resenas": [r.id for r in self._resenas],
        }
