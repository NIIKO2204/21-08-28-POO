from contenido import Contenido
from cancion import Cancion
from podcast import Podcast
from artista import Artista

def main():
    # CREAR CANCIONES

    cancion_uno =Cancion("beat it","3.0","POP")
    cancion_dos =Cancion("bad","2.1","POP")


    # ARTISTA
    artista = Artista("Michael Jackson","POP")

    # AGREGAR CANCIONES

    artista.agregar_canciones(cancion_uno)
    artista.agregar_canciones(cancion_dos)

    artista.mostrar_informacion()


if __name__ == "__main__":
    main()

