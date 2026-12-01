"""Análisis exploratorio y visualización sobre el JSON (diccionarios)."""
import json
import os
from collections import Counter, defaultdict

from modelo.excepciones import ErrorAnalisisError


class AnalizadorDatos:
    """Lee el JSON con json.load() y trabaja con listas y diccionarios."""

    def __init__(self, ruta_archivo, carpeta_graficas=None):
        self._ruta_archivo = ruta_archivo
        self._carpeta_graficas = carpeta_graficas or os.path.dirname(ruta_archivo)
        self._datos = {}

    # ---------- Lectura ----------
    def cargar_datos(self):
        try:
            with open(self._ruta_archivo, "r", encoding="utf-8") as archivo:
                self._datos = json.load(archivo)
        except FileNotFoundError:
            raise ErrorAnalisisError(
                "No existe el archivo JSON. Primero use la opción 8 (Guardar información).")
        except json.JSONDecodeError:
            raise ErrorAnalisisError("El archivo JSON está dañado o vacío.")
        except OSError as error:
            raise ErrorAnalisisError(f"No se pudo leer el archivo: {error}")
        for clave in ("peliculas", "resenas"):
            if clave not in self._datos:
                raise ErrorAnalisisError(f"Al archivo JSON le falta la sección '{clave}'.")
        if not self._datos["peliculas"]:
            raise ErrorAnalisisError("No hay películas guardadas para analizar.")

    # ---------- Estadísticas ----------
    def peliculas_por_genero(self):
        """{genero: cantidad de películas}"""
        conteo = Counter(p["genero"] for p in self._datos["peliculas"])
        return dict(conteo.most_common())

    def top_peliculas(self, cantidad=5):
        """Top por calificación promedio: [(titulo, promedio, num_reseñas)]"""
        titulos = {p["id"]: p["titulo"] for p in self._datos["peliculas"]}
        califs = defaultdict(list)
        for r in self._datos["resenas"]:
            califs[r["id_pelicula"]].append(r["calificacion"])
        ranking = [(titulos[idp], sum(v) / len(v), len(v))
                   for idp, v in califs.items() if idp in titulos]
        ranking.sort(key=lambda t: (-t[1], -t[2], t[0]))
        return ranking[:cantidad]

    def generos_mas_resenados(self):
        """{genero: número de reseñas}"""
        generos = {p["id"]: p["genero"] for p in self._datos["peliculas"]}
        conteo = Counter(generos[r["id_pelicula"]]
                         for r in self._datos["resenas"]
                         if r["id_pelicula"] in generos)
        return dict(conteo.most_common())

    # ---------- Gráficas ----------
    def _graficar_barras(self, etiquetas, valores, titulo, xlabel, ylabel,
                         archivo, limite_y=None):
        import matplotlib.pyplot as plt
        from matplotlib.ticker import MaxNLocator

        figura, eje = plt.subplots(figsize=(9, 5.5))
        barras = eje.bar(etiquetas, valores, color="#2E86AB", edgecolor="black")
        eje.set_title(titulo, fontsize=14, fontweight="bold")
        eje.set_xlabel(xlabel)
        eje.set_ylabel(ylabel)
        if limite_y:
            eje.set_ylim(0, limite_y)
        else:
            eje.yaxis.set_major_locator(MaxNLocator(integer=True))
        for barra, valor in zip(barras, valores):
            texto = f"{valor:.2f}" if isinstance(valor, float) else str(valor)
            eje.annotate(texto, (barra.get_x() + barra.get_width() / 2, barra.get_height()),
                         ha="center", va="bottom", fontsize=10)
        plt.setp(eje.get_xticklabels(), rotation=25, ha="right")
        eje.grid(axis="y", linestyle="--", alpha=0.5)
        figura.tight_layout()
        ruta = os.path.join(self._carpeta_graficas, archivo)
        figura.savefig(ruta, dpi=120)
        return ruta

    def ejecutar_analisis(self, mostrar_graficas=True):
        """Calcula las 3 estadísticas, las imprime, las interpreta y grafica."""
        self.cargar_datos()
        por_genero = self.peliculas_por_genero()
        top = self.top_peliculas(5)
        resenados = self.generos_mas_resenados()

        print("\n=== ANÁLISIS DE DATOS ALMACENADOS ===")
        print(f"Películas: {len(self._datos['peliculas'])} | "
              f"Usuarios: {len(self._datos.get('usuarios', []))} | "
              f"Reseñas: {len(self._datos['resenas'])}")

        print("\n1) Películas por género:")
        for g, n in por_genero.items():
            print(f"   {g}: {n}")
        print("\n2) Top 5 películas mejor calificadas:")
        if not top:
            print("   (aún no hay reseñas)")
        for i, (t, prom, n) in enumerate(top, 1):
            print(f"   {i}. {t}: {prom:.2f}/5 ({n} reseña(s))")
        print("\n3) Reseñas por género:")
        if not resenados:
            print("   (aún no hay reseñas)")
        for g, n in resenados.items():
            print(f"   {g}: {n}")

        print("\n--- Interpretación de resultados ---")
        g_top, n_top = next(iter(por_genero.items()))
        print(f"* El género con más títulos en el catálogo es {g_top} ({n_top}).")
        if top:
            print(f"* La película mejor valorada es «{top[0][0]}» con {top[0][1]:.2f}/5.")
        if resenados:
            g_res, n_res = next(iter(resenados.items()))
            print(f"* El género que más interés genera (más reseñas) es {g_res} ({n_res}).")
            if g_res != g_top:
                print("* El género más reseñado no coincide con el más abundante del "
                      "catálogo: los usuarios no necesariamente opinan más sobre lo "
                      "que más se ofrece.")
            else:
                print("* El género más reseñado coincide con el más abundante del catálogo.")

        try:
            rutas = [self._graficar_barras(
                list(por_genero.keys()), list(por_genero.values()),
                "Películas por género", "Género", "Cantidad de películas",
                "grafica_peliculas_por_genero.png")]
            if top:
                rutas.append(self._graficar_barras(
                    [t[0] for t in top], [round(t[1], 2) for t in top],
                    "Top 5 películas mejor calificadas", "Película",
                    "Calificación promedio", "grafica_top_peliculas.png", limite_y=5.5))
            if resenados:
                rutas.append(self._graficar_barras(
                    list(resenados.keys()), list(resenados.values()),
                    "Géneros más reseñados", "Género", "Número de reseñas",
                    "grafica_generos_resenados.png"))
        except ImportError:
            raise ErrorAnalisisError(
                "Matplotlib no está instalado. Ejecute: pip install matplotlib")
        except OSError as error:
            raise ErrorAnalisisError(f"No se pudieron guardar las gráficas: {error}")

        print("\nGráficas guardadas en:")
        for ruta in rutas:
            print(f"  - {ruta}")
        if mostrar_graficas:
            import matplotlib.pyplot as plt
            plt.show()
        else:
            import matplotlib.pyplot as plt
            plt.close("all")
