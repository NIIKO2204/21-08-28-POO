class Album:
    def __init__(self,titulo,anio):
        self.titulo = titulo
        self.anio = anio
        self.canciones = []

    def agregar_cancion(self,cancion):
        self.canciones.append(cancion)
        print(f"se ha agregado la cancion {cancion.titulo} en el album")

    def mostrar_album(self):
        print("\n---INFORMACION ALBUM---")
        print(f"TITULO:{self.titulo}")
        print(f"AÑO:{self.anio}")
        print("Canciones:")
        if len(self.canciones) == 0:
            print("No hay canciones")
        else:
            for i in self.canciones:
                print({i.titulo})
    