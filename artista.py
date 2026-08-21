class Artista:
    def __init__(self,nombre,genero):
        self.nombre = nombre
        self.genero = genero
        self.canciones = []

    def agregar_canciones(self, cancion):

        self.canciones.append(cancion)
        print(f"{cancion.titulo} se ha agregado")
        print(f"al artista {self.nombre}")

    def mostrar_informacion(self):
        print("\n----Artista----")
        print(f"Artista:{self.nombre}")
        print(f"Genero:{self.genero}")

        print("Canciones:")

        if len(self.canciones) == 0:
            print("No hay canciones del artista")
        else:
            for cancion in self.canciones:
                print(f"{cancion.titulo}")
