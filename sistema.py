"""Clase coordinadora: guarda las listas y aplica las reglas del sistema."""
from gestionDatos.interfaz_persistencia import InterfazPersistencia
from modelo.director import Director
from modelo.excepciones import DatoInvalidoError, ErrorCargaError, ErrorSistema
from modelo.pelicula import Pelicula
from modelo.usuario import Usuario


class SistemaRecomendacion:
    """Mantiene el catálogo y los registros. Recibe la persistencia por
    inyección de dependencias, de modo que solo conoce la interfaz."""

    def __init__(self, persistencia):
        if not isinstance(persistencia, InterfazPersistencia):
            raise TypeError("La persistencia debe implementar InterfazPersistencia.")
        self._persistencia = persistencia
        self._directores = []
        self._peliculas = []
        self._usuarios = []
        self._resenas = []

    # Copias de solo lectura
    @property
    def directores(self):
        return list(self._directores)

    @property
    def peliculas(self):
        return list(self._peliculas)

    @property
    def usuarios(self):
        return list(self._usuarios)

    @property
    def resenas(self):
        return list(self._resenas)

    # ---------- Registros ----------
    def registrar_director(self, nombre, nacionalidad):
        if any(d.nombre.lower() == str(nombre).strip().lower() for d in self._directores):
            raise DatoInvalidoError(f"Ya existe un director llamado '{nombre}'.")
        director = Director(nombre, nacionalidad)
        self._directores.append(director)
        return director

    def registrar_pelicula(self, titulo, genero, duracion, anio, sinopsis, director):
        pelicula = Pelicula(titulo, genero, duracion, anio, sinopsis, director)
        # Se valida duplicado después de normalizar (la película ya enlazó al director)
        for otra in self._peliculas:
            if (otra.titulo.lower() == pelicula.titulo.lower()
                    and otra.anio == pelicula.anio):
                director.quitar_pelicula(pelicula)
                raise DatoInvalidoError(
                    f"La película «{pelicula.titulo}» ({pelicula.anio}) ya está registrada.")
        self._peliculas.append(pelicula)
        return pelicula

    def registrar_usuario(self, nombre, correo):
        usuario = Usuario(nombre, correo)
        if any(u.correo == usuario.correo for u in self._usuarios):
            raise DatoInvalidoError(f"Ya existe un usuario con el correo {usuario.correo}.")
        self._usuarios.append(usuario)
        return usuario

    def registrar_resena(self, usuario, pelicula, calificacion, comentario):
        resena = usuario.escribir_resena(pelicula, calificacion, comentario)
        self._resenas.append(resena)
        return resena

    # ---------- Persistencia ----------
    def guardar(self):
        return self._persistencia.guardar(
            self._directores, self._peliculas, self._usuarios, self._resenas)

    def cargar(self):
        """Reconstruye los objetos a partir del JSON guardado.

        Devuelve True si cargó información, False si no había archivo.
        """
        datos = self._persistencia.cargar()
        if datos is None:
            return False
        try:
            directores, peliculas, usuarios = {}, {}, {}
            for d in datos["directores"]:
                obj = self.registrar_director(d["nombre"], d["nacionalidad"])
                obj.restaurar_id(d["id"])
                directores[d["id"]] = obj
            for p in datos["peliculas"]:
                obj = self.registrar_pelicula(p["titulo"], p["genero"], p["duracion"], p["anio"],
                                              p["sinopsis"], directores[p["id_director"]])
                obj.restaurar_id(p["id"])
                peliculas[p["id"]] = obj
            for u in datos["usuarios"]:
                obj = self.registrar_usuario(u["nombre"], u["correo"])
                obj.restaurar_id(u["id"])
                usuarios[u["id"]] = obj
            for r in datos["resenas"]:
                obj = self.registrar_resena(usuarios[r["id_usuario"]], peliculas[r["id_pelicula"]],
                                            r["calificacion"], r["comentario"])
                obj.restaurar_id(r["id"])
        except (KeyError, TypeError, AttributeError) as error:
            self._directores, self._peliculas, self._usuarios, self._resenas = [], [], [], []
            raise ErrorCargaError(f"El archivo JSON no tiene la estructura esperada ({error}).")
        except ErrorSistema as error:
            self._directores, self._peliculas, self._usuarios, self._resenas = [], [], [], []
            raise ErrorCargaError(f"Los datos guardados no son válidos: {error}")
        return True
