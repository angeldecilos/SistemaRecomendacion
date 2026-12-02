"""Excepciones propias del sistema de recomendación de películas."""


class ErrorSistema(Exception):
    """Excepción base de la que heredan todos los errores del sistema."""


class DatoInvalidoError(ErrorSistema):
    """Se lanza cuando un dato capturado no cumple las validaciones."""


class CalificacionInvalidaError(DatoInvalidoError):
    """Se lanza cuando la calificación no es un entero entre 1 y 5."""


class SinResenasError(ErrorSistema):
    """Se lanza al pedir recomendaciones a un usuario sin reseñas."""


class ErrorGuardadoError(ErrorSistema):
    """Se lanza cuando ocurre un problema al guardar el archivo JSON."""


class ErrorAnalisisError(ErrorSistema):
    """Se lanza cuando no se puede leer o analizar el archivo JSON."""


class ErrorCargaError(ErrorSistema):
    """Se lanza cuando el archivo JSON no se puede leer o está dañado."""
