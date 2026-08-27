from contenido import Contenido
from cancion import Cancion
from podcast import Podcast
from artista import Artista
from usuario import Usuario
from album import Album
from playlist import Playlist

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

    # CREAMOS AL USUARIO
    user1 = Usuario("niko","niko@gmail.com",True)
    user1.mostrar_informacionU()
    play1 = user1.crear_playlist("PIP")
    user1.agregar_playlist(play1)
    user1.mostrar_informacionU()

if __name__ == "__main__":
    main()

