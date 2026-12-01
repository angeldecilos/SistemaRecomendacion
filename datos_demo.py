"""Datos de ejemplo para probar rápido el sistema (python main.py --demo)."""


def cargar_datos_demo(sistema):
    # ---------------- DIRECTORES ----------------
    nolan = sistema.registrar_director("Christopher Nolan", "Británico")
    cameron = sistema.registrar_director("James Cameron", "Canadiense")
    del_toro = sistema.registrar_director("Guillermo del Toro", "Mexicano")
    villeneuve = sistema.registrar_director("Denis Villeneuve", "Canadiense")
    fincher = sistema.registrar_director("David Fincher", "Estadounidense")

    # ---------------- PELÍCULAS ----------------
    # (titulo, genero, duracion, anio, sinopsis, director)
    datos = [
        # Christopher Nolan
        ("Inception", "Ciencia ficción", 148, 2010, "Sueños dentro de sueños", nolan),
        ("Interstellar", "Ciencia ficción", 169, 2014, "Viaje espacial", nolan),
        ("Dunkerque", "Bélica", 106, 2017,
         "Evacuación de soldados aliados en la playa.", nolan),
        # James Cameron
        ("Titanic", "Drama", 195, 1997, "Historia romántica", cameron),
        # Guillermo del Toro
        ("El laberinto del fauno", "Fantasía", 118, 2006,
         "Una joven descubre un mundo fantástico durante la España franquista.", del_toro),
        ("La forma del agua", "Fantasía romántica", 123, 2017,
         "Una mujer desarrolla una conexión con una criatura anfibia.", del_toro),
        ("Pacific Rim", "Ciencia ficción", 131, 2013,
         "Pilotos controlan enormes robots para combatir monstruos gigantes.", del_toro),
        ("Hellboy", "Acción/Fantasía", 122, 2004,
         "Un demonio criado por humanos protege al mundo de amenazas sobrenaturales.",
         del_toro),
        ("Cronos", "Terror", 94, 1993,
         "Un anticuario encuentra un artefacto que da vida eterna.", del_toro),
        # Denis Villeneuve
        ("Dune", "Ciencia ficción", 155, 2021,
         "Un joven noble viaja al planeta desértico Arrakis.", villeneuve),
        ("Prisioneros", "Suspenso", 153, 2013,
         "Un padre busca a su hija desaparecida.", villeneuve),
        ("Sicario", "Suspenso", 121, 2015,
         "Una agente del FBI entra a la guerra contra el narco.", villeneuve),
        # David Fincher
        ("Se7en", "Suspenso", 127, 1995,
         "Dos detectives persiguen a un asesino serial.", fincher),
        ("Zodiac", "Suspenso", 157, 2007,
         "La búsqueda de un asesino que envía cartas a la prensa.", fincher),
        ("Perdida", "Drama", 149, 2014,
         "La desaparición de una mujer destapa secretos matrimoniales.", fincher),
    ]
    p = {}
    for titulo, genero, duracion, anio, sinopsis, director in datos:
        p[titulo] = sistema.registrar_pelicula(
            titulo, genero, duracion, anio, sinopsis, director)

    # ---------------- USUARIOS ----------------
    ana = sistema.registrar_usuario("Ana López", "ana@correo.com")
    luis = sistema.registrar_usuario("Luis Pérez", "luis@correo.com")
    sistema.registrar_usuario("Marta Ruiz", "marta@correo.com")  # sin reseñas

    # ---------------- RESEÑAS ----------------
    resenas = [
        (ana, "Interstellar", 5, "Emocionante y visualmente increíble."),
        (ana, "Inception", 5, "Una trama muy ingeniosa."),
        (ana, "Pacific Rim", 4, "Acción espectacular con robots gigantes."),
        (ana, "Se7en", 4, "Oscura y muy tensa."),
        (luis, "Dune", 4, "Gran ambientación y banda sonora."),
        (luis, "Prisioneros", 5, "Un suspenso que no te suelta."),
        (luis, "Zodiac", 4, "Lenta pero fascinante."),
        (luis, "Perdida", 3, "Interesante, pero larga."),
        (luis, "Titanic", 4, "Una historia de amor memorable."),
    ]
    for usuario, titulo, calificacion, comentario in resenas:
        sistema.registrar_resena(usuario, p[titulo], calificacion, comentario)
