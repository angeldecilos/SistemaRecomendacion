"""Sistema de recomendación de películas - Menú en consola."""
import os
import sys

from analisis.analizador_datos import AnalizadorDatos
from datos_demo import cargar_datos_demo
from gestionDatos.gestor_archivos import GestorArchivos
from modelo.excepciones import DatoInvalidoError, ErrorSistema, SinResenasError
from sistema import SistemaRecomendacion

CARPETA_BASE = os.path.dirname(os.path.abspath(__file__))
RUTA_JSON = os.path.join(CARPETA_BASE, "datos", "datos.json")

MENU = """
========== SISTEMA DE RECOMENDACIÓN DE PELÍCULAS ==========
 1. Registrar director
 2. Registrar película
 3. Registrar usuario
 4. Consultar catálogo de películas
 5. Registrar reseña
 6. Consultar historial de reseñas
 7. Generar recomendaciones
 8. Guardar información
 9. Analizar datos almacenados
10. Salir
11. Demostración de polimorfismo y duck typing (extra)
==========================================================="""


# ---------------------------------------------------------------- utilidades
def pedir_texto(mensaje):
    return input(mensaje).strip()


def pedir_entero(mensaje):
    valor = input(mensaje).strip()
    try:
        return int(valor)
    except ValueError:
        raise DatoInvalidoError(f"'{valor}' no es un número entero válido.")


def elegir(elementos, titulo, describir=str):
    """Muestra una lista numerada y devuelve el elemento elegido."""
    if not elementos:
        raise DatoInvalidoError(f"No hay {titulo} registrados todavía.")
    print(f"\nSeleccione {titulo}:")
    for i, elemento in enumerate(elementos, 1):
        print(f"  {i}. {describir(elemento)}")
    posicion = pedir_entero("Número: ")
    if not 1 <= posicion <= len(elementos):
        raise DatoInvalidoError("La opción elegida no existe en la lista.")
    return elementos[posicion - 1]


# ------------------------------------------------------------ duck typing
def mostrar_elementos(elementos):
    """Duck typing: no importa la clase, solo que el objeto tenga
    el método mostrar_informacion()."""
    for elemento in elementos:
        elemento.mostrar_informacion()


# ----------------------------------------------------------------- opciones
class MenuConsola:
    def __init__(self, sistema):
        self._sistema = sistema

    def registrar_director(self):
        nombre = pedir_texto("Nombre del director: ")
        nacionalidad = pedir_texto("Nacionalidad: ")
        director = self._sistema.registrar_director(nombre, nacionalidad)
        print(f"Director registrado: {director.descripcion()}")

    def registrar_pelicula(self):
        director = elegir(self._sistema.directores, "el director", lambda d: d.nombre)
        titulo = pedir_texto("Título: ")
        genero = pedir_texto("Género (ej. Ciencia Ficción, Suspenso, Drama): ")
        duracion = pedir_entero("Duración (minutos): ")
        anio = pedir_entero("Año de estreno: ")
        sinopsis = pedir_texto("Sinopsis: ")
        pelicula = self._sistema.registrar_pelicula(
            titulo, genero, duracion, anio, sinopsis, director)
        print(f"Película registrada: {pelicula}")

    def registrar_usuario(self):
        nombre = pedir_texto("Nombre del usuario: ")
        correo = pedir_texto("Correo electrónico: ")
        usuario = self._sistema.registrar_usuario(nombre, correo)
        print(f"Usuario registrado: {usuario.descripcion()}")

    def consultar_catalogo(self):
        peliculas = self._sistema.peliculas
        if not peliculas:
            raise DatoInvalidoError("El catálogo está vacío.")
        print("\n--- CATÁLOGO DE PELÍCULAS ---")
        mostrar_elementos(peliculas)
        ver = pedir_texto("\n¿Ver las reseñas de una película? (s/n): ").lower()
        if ver == "s":
            elegir(peliculas, "la película", lambda p: p.titulo).mostrar_resenas()

    def registrar_resena(self):
        usuario = elegir(self._sistema.usuarios, "el usuario", lambda u: u.nombre)
        pelicula = elegir(self._sistema.peliculas, "la película", str)
        calificacion = pedir_entero("Calificación (1 a 5 estrellas): ")
        comentario = pedir_texto("Comentario: ")
        resena = self._sistema.registrar_resena(usuario, pelicula, calificacion, comentario)
        print("Reseña registrada:")
        resena.mostrar_informacion()

    def consultar_historial(self):
        usuario = elegir(self._sistema.usuarios, "el usuario", lambda u: u.nombre)
        print()
        usuario.consultar_historial()

    def generar_recomendaciones(self):
        usuario = elegir(self._sistema.usuarios, "el usuario", lambda u: u.nombre)
        try:
            recomendadas = usuario.recibir_recomendaciones(self._sistema.peliculas)
        except SinResenasError as error:
            print(f"{error}")
            return
        generos = ", ".join(f"{g} ({n})" for g, n in usuario.generos_de_interes())
        print(f"\nGéneros de interés de {usuario.nombre}: {generos}")
        if not recomendadas:
            print("No hay películas nuevas por recomendar en esos géneros.")
            return
        print("Películas recomendadas:")
        for i, p in enumerate(recomendadas, 1):
            calif = (f"{p.promedio_calificacion():.1f}/5" if p.resenas
                     else "sin calificaciones")
            print(f"  {i}. {p.titulo} ({p.anio}) - {p.genero} - {calif}")

    def guardar(self):
        ruta = self._sistema.guardar()
        print(f"Información guardada en: {ruta}")

    def analizar(self):
        AnalizadorDatos(RUTA_JSON).ejecutar_analisis()

    def demostracion(self):
        s = self._sistema
        personas = s.directores[:1] + s.usuarios[:1]
        if not (personas and s.peliculas and s.resenas):
            raise DatoInvalidoError(
                "Registre al menos un director, un usuario, una película y una reseña.")
        print("\n--- Polimorfismo (misma llamada, distinto comportamiento) ---")
        for persona in s.directores[:1] + s.usuarios[:1]:
            print(f"{type(persona).__name__}.descripcion() -> {persona.descripcion()}")
        print("\n--- Duck typing (clases sin relación de herencia) ---")
        mezcla = [s.peliculas[0], s.directores[0], s.usuarios[0], s.resenas[0]]
        print("Tipos:", ", ".join(type(o).__name__ for o in mezcla))
        mostrar_elementos(mezcla)

    def ejecutar(self):
        acciones = {
            "1": self.registrar_director, "2": self.registrar_pelicula,
            "3": self.registrar_usuario, "4": self.consultar_catalogo,
            "5": self.registrar_resena, "6": self.consultar_historial,
            "7": self.generar_recomendaciones, "8": self.guardar,
            "9": self.analizar, "11": self.demostracion,
        }
        while True:
            print(MENU)
            try:
                opcion = input("Elija una opción: ").strip()
            except (EOFError, KeyboardInterrupt):
                print("\nSaliendo del sistema...")
                break
            if opcion == "10":
                print("¡Hasta pronto!")
                break
            accion = acciones.get(opcion)
            if accion is None:
                print("Opción inválida. Elija un número del menú.")
                continue
            try:
                accion()
            except ErrorSistema as error:
                print(f"Error: {error}")
            except (EOFError, KeyboardInterrupt):
                print("\nOperación cancelada.")
            except Exception as error:  # error inesperado: no cierra el programa
                print(f"Ocurrió un error inesperado: {error}")


def main():
    sistema = SistemaRecomendacion(GestorArchivos(RUTA_JSON))
    if "--demo" in sys.argv:
        cargar_datos_demo(sistema)
        print("(Datos de demostración cargados)")
    else:
        try:
            if sistema.cargar():
                print(f"(Información recuperada de datos.json: {len(sistema.directores)} director(es), "
                      f"{len(sistema.peliculas)} película(s), {len(sistema.usuarios)} usuario(s), "
                      f"{len(sistema.resenas)} reseña(s))")
        except ErrorSistema as error:
            print(f"No se pudo recuperar la información guardada: {error}")
    MenuConsola(sistema).ejecutar()


if __name__ == "__main__":
    main()
