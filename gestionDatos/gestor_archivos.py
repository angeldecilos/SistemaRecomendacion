"""Persistencia en archivo JSON."""
import json
import os

from gestionDatos.interfaz_persistencia import InterfazPersistencia
from modelo.excepciones import ErrorCargaError,ErrorGuardadoError


class GestorArchivos(InterfazPersistencia):
    """Guarda directores, películas, usuarios y reseñas en un JSON.

    Las relaciones se conservan mediante identificadores (id_director,
    id_usuario, id_pelicula, etc.).
    """

    def __init__(self, ruta_archivo):
        self._ruta_archivo = ruta_archivo

    @property
    def ruta_archivo(self):
        return self._ruta_archivo

    def guardar(self, directores, peliculas, usuarios, resenas):
        # Duck typing: cualquier objeto con a_diccionario() puede guardarse
        datos = {
            "directores": [d.a_diccionario() for d in directores],
            "peliculas": [p.a_diccionario() for p in peliculas],
            "usuarios": [u.a_diccionario() for u in usuarios],
            "resenas": [r.a_diccionario() for r in resenas],
        }
        try:
            carpeta = os.path.dirname(self._ruta_archivo)
            if carpeta:
                os.makedirs(carpeta, exist_ok=True)
            with open(self._ruta_archivo, "w", encoding="utf-8") as archivo:
                json.dump(datos, archivo, ensure_ascii=False, indent=4)
        except (OSError, TypeError, ValueError) as error:
            raise ErrorGuardadoError(
                f"No se pudo guardar el archivo '{self._ruta_archivo}': {error}")
        return self._ruta_archivo

    def cargar(self):
     """Lee el JSON y devuelve el diccionario con los datos.

     Devuelve None si el archivo todavía no existe (primera ejecución).
     """
     if not os.path.exists(self._ruta_archivo):
         return None
     try:
         with open(self._ruta_archivo, "r", encoding="utf-8") as archivo:
             datos = json.load(archivo)
     except json.JSONDecodeError:
         raise ErrorCargaError("El archivo JSON está dañado o vacío.")
     except OSError as error:
         raise ErrorCargaError(f"No se pudo leer '{self._ruta_archivo}': {error}")
     if not isinstance(datos, dict):
         raise ErrorCargaError("El archivo JSON no tiene el formato esperado.")
     return datos