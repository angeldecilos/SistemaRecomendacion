"""Clase Resena: opinión de un usuario sobre una película."""
from modelo.excepciones import CalificacionInvalidaError, DatoInvalidoError


class Resena:
    """Representa una reseña como objeto independiente.

    Relaciona a un Usuario (autor) con una Película (reseñada).
    """

    _contador = 0

    def __init__(self, calificacion, comentario, usuario, pelicula):
        self.calificacion = calificacion   # setter con validación
        self.comentario = comentario       # setter con validación
        self._usuario = usuario
        self._pelicula = pelicula
        Resena._contador += 1
        self._id = f"R{Resena._contador:03d}"

    # ---------- Validación ----------
    @staticmethod
    def validar_calificacion(valor):
        """Valida y devuelve la calificación como entero entre 1 y 5."""
        if isinstance(valor, bool):
            raise CalificacionInvalidaError("La calificación debe ser un número.")
        try:
            numero = int(valor)
        except (TypeError, ValueError):
            raise CalificacionInvalidaError(
                f"'{valor}' no es una calificación válida; use un entero de 1 a 5.")
        if isinstance(valor, float) and valor != numero:
            raise CalificacionInvalidaError("La calificación debe ser un entero.")
        if not 1 <= numero <= 5:
            raise CalificacionInvalidaError(
                f"La calificación {numero} está fuera del rango permitido (1 a 5).")
        return numero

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
    def calificacion(self):
        return self._calificacion

    @calificacion.setter
    def calificacion(self, valor):
        self._calificacion = self.validar_calificacion(valor)

    @property
    def comentario(self):
        return self._comentario

    @comentario.setter
    def comentario(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise DatoInvalidoError("El comentario no puede estar vacío.")
        if len(valor.strip()) > 500:
            raise DatoInvalidoError("El comentario no puede exceder 500 caracteres.")
        self._comentario = valor.strip()

    @property
    def usuario(self):
        return self._usuario

    @property
    def pelicula(self):
        return self._pelicula

    # ---------- Comportamiento ----------
    def mostrar_informacion(self):
        estrellas = "★" * self._calificacion + "☆" * (5 - self._calificacion)
        print(f"  {estrellas} ({self._calificacion}/5) "
              f"{self._usuario.nombre} sobre «{self._pelicula.titulo}»")
        print(f"     \"{self._comentario}\"")

    def a_diccionario(self):
        return {
            "id": self._id,
            "calificacion": self._calificacion,
            "comentario": self._comentario,
            "id_usuario": self._usuario.id,
            "id_pelicula": self._pelicula.id,
        }
