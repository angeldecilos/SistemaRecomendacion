"""Clase Director (hereda de Persona)."""
from modelo.excepciones import DatoInvalidoError
from modelo.persona import Persona


class Director(Persona):
    """Director de cine que puede dirigir varias películas (1 a muchas)."""

    _contador = 0

    def __init__(self, nombre, nacionalidad):
        super().__init__(nombre)
        self.nacionalidad = nacionalidad
        self._peliculas = []
        Director._contador += 1
        self._id = f"D{Director._contador:03d}"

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
    def nacionalidad(self):
        return self._nacionalidad

    @nacionalidad.setter
    def nacionalidad(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 3:
            raise DatoInvalidoError(
                "La nacionalidad debe ser un texto de al menos 3 caracteres.")
        self._nacionalidad = valor.strip().title()

    @property
    def peliculas(self):
        """Copia de la filmografía (evita modificarla desde fuera)."""
        return list(self._peliculas)

    def agregar_pelicula(self, pelicula):
        """Agrega una película a la filmografía del director."""
        if not hasattr(pelicula, "titulo"):
            raise DatoInvalidoError("Solo se pueden agregar películas.")
        if pelicula not in self._peliculas:
            self._peliculas.append(pelicula)

    def quitar_pelicula(self, pelicula):
        """Quita una película de la filmografía (p. ej. si se rechazó el registro)."""
        if pelicula in self._peliculas:
            self._peliculas.remove(pelicula)

    def mostrar_filmografia(self):
        print(f"Filmografía de {self.nombre}:")
        if not self._peliculas:
            print("  (sin películas registradas)")
        for p in self._peliculas:
            print(f"  - {p.titulo} ({p.anio}) [{p.genero}]")

    # ---------- Polimorfismo: métodos sobrescritos ----------
    def descripcion(self):
        return (f"Director: {self.nombre} ({self.nacionalidad}) - "
                f"{len(self._peliculas)} película(s)")

    def mostrar_informacion(self):
        print(f"[{self._id}] {self.descripcion()}")
        self.mostrar_filmografia()

    def a_diccionario(self):
        return {
            "id": self._id,
            "nombre": self.nombre,
            "nacionalidad": self.nacionalidad,
            "ids_peliculas": [p.id for p in self._peliculas],
        }
