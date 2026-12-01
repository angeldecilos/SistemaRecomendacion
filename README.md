# Sistema de recomendación de películas

|       **Universidad Autónoma de Tamaulipas**       |
|:--------------------------------------------------:|
|       **Facultad de Ingeniería y Ciencias**        |
|   **Materia:** Programación Orientada a Objetos    |
| **Actividad:** Producto Integrador (Actividad 7.1) |

Sistema en consola, desarrollado en Python con Programación Orientada a Objetos, que permite
administrar un catálogo de películas, registrar reseñas de usuarios y generar recomendaciones
personalizadas según la frecuencia de los géneros reseñados. La información se guarda en un
archivo JSON y puede analizarse con gráficas de Matplotlib.

## Requisitos

- Python 3.8 o superior
- Matplotlib (solo para la opción 9, análisis y gráficas):

```bash
pip install matplotlib
```

## Ejecución

En la terminal desde la carpeta `SistemaRecomendacion/`:

```bash
python main.py          # sistema vacío
python main.py --demo   # carga datos de ejemplo (directores, películas, usuarios y reseñas)
```

## Menú del programa

| Opción | Función |
|-------:|---------|
| 1 | Registrar director |
| 2 | Registrar película (se elige el director de la lista) |
| 3 | Registrar usuario |
| 4 | Consultar catálogo de películas (y sus reseñas) |
| 5 | Registrar reseña (calificación de 1 a 5 y comentario) |
| 6 | Consultar historial de reseñas de un usuario |
| 7 | Generar recomendaciones |
| 8 | Guardar información en `datos/datos.json` |
| 9 | Analizar datos almacenados (estadísticas, interpretación y gráficas) |
| 10 | Salir |
| 11 | Demostración de polimorfismo y duck typing (extra) |

> Para usar la opción 9 primero debe guardarse la información con la opción 8.

## Motor de recomendación

1. Se identifican los géneros de las películas que el usuario ha reseñado.
2. Se cuentan y se ordenan por frecuencia.
3. Se buscan en el catálogo películas de esos géneros.
4. Se excluyen las que el usuario ya reseñó.
5. Se muestran ordenadas por la frecuencia del género y, en caso de empate, por calificación promedio.

Si el usuario no tiene reseñas, el sistema le indica que debe registrar al menos una.
No se usa inteligencia artificial: solo conteo de géneros.

## Estructura del proyecto

```
SistemaRecomendacion/
├── main.py                      # Menú en consola
├── sistema.py                   # Coordina listas y reglas del sistema
├── datos_demo.py                # Datos de ejemplo (--demo)
├── modelo/
│   ├── persona.py               # Clase abstracta Persona
│   ├── usuario.py               # Usuario (hereda de Persona)
│   ├── director.py              # Director (hereda de Persona)
│   ├── pelicula.py              # Película
│   ├── resena.py                # Reseña
│   └── excepciones.py           # Excepciones propias
├── gestionDatos/
│   ├── interfaz_persistencia.py # Interfaz (ABC) de persistencia
│   └── gestor_archivos.py       # Implementación: guarda en JSON
├── analisis/
│   └── analizador_datos.py      # Estadísticas y gráficas (Matplotlib)
└── datos/
    └── datos.json               # Se genera al guardar
```

## Conceptos de POO aplicados

| Concepto | Dónde se aplica |
|----------|-----------------|
| Encapsulamiento | Atributos privados con `@property` y validación en los setters (todas las clases del modelo) |
| Herencia | `Usuario` y `Director` heredan de `Persona` |
| Clase abstracta | `Persona(ABC)` con los métodos abstractos `descripcion()` y `mostrar_informacion()` |
| Polimorfismo | `descripcion()` y `mostrar_informacion()` sobrescritos en `Usuario` y `Director` |
| Duck typing | `mostrar_elementos()` en `main.py` funciona con `Pelicula`, `Director`, `Usuario` y `Resena` |
| Interfaz | `InterfazPersistencia(ABC)` implementada por `GestorArchivos`; `SistemaRecomendacion` solo depende de la interfaz |
| Relaciones | Director 1..* Película · Película 1..* Reseña · Usuario 1..* Reseña |
| Excepciones | `DatoInvalidoError`, `CalificacionInvalidaError`, `SinResenasError`, `ErrorGuardadoError`, `ErrorAnalisisError` (todas heredan de `ErrorSistema`) |

## Formato del JSON

Las relaciones se conservan mediante identificadores:

```json
{
    "directores": [{"id": "D001", "nombre": "...", "nacionalidad": "...", "ids_peliculas": ["P001"]}],
    "peliculas":  [{"id": "P001", "titulo": "...", "genero": "...", "duracion": 148, "anio": 2010,
                    "sinopsis": "...", "id_director": "D001"}],
    "usuarios":   [{"id": "U001", "nombre": "...", "correo": "...", "ids_resenas": ["R001"]}],
    "resenas":    [{"id": "R001", "calificacion": 5, "comentario": "...",
                    "id_usuario": "U001", "id_pelicula": "P001"}]
}
```

## Validaciones principales

- Nombres, títulos, géneros y sinopsis no vacíos y con longitud mínima.
- Correo con formato válido y único por usuario.
- Duración entre 1 y 600 minutos; año entre 1888 y el año actual + 5.
- Calificación entera entre 1 y 5; un usuario solo puede reseñar una película una vez.
- No se permiten directores ni películas duplicadas.
- Errores de lectura o escritura de archivos controlados con excepciones; el programa no se cierra por entradas inválidas.

## Análisis de datos (opción 9)

Lee `datos/datos.json` con `json.load()` y trabaja directamente con listas y diccionarios.
Genera tres gráficas de barras (se muestran y se guardan como PNG en `datos/`):

- Películas por género
- Top 5 de películas mejor calificadas
- Géneros más reseñados

También imprime una interpretación breve de los resultados.

## Notas

- Los géneros se capturan como texto libre y se normalizan (`terror` y `Terror` cuentan igual), pero
  "Fantasía" y "Fantasía romántica" se consideran géneros distintos.
- Por indicación de la actividad, no se reconstruyen los objetos desde el JSON al iniciar el programa.
