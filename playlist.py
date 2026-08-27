class Playlist:
    def __init__(self,nombre,descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
        self.canciones = []

    def agregar_cancion(self,cancion):
        self.canciones.append(cancion)
        print(f"Se agregado la cancion la {cancion.titulo} a la playlist {self.titulo}")

    def eliminar_cancion(self,cancion):
        for i in self.canciones:
            if i == cancion:
                self.canciones.remove(cancion)

    def mostrar_playlist(self):
        print("\n---INFORMACION DE PLAYLIST---")
        print(f"NOMBRE:{self.cancion}")        
        print(f"DESCRIPCION:{self.descripcion}")
        print("CANCIONES:")
        if len(self.canciones) == 0:
            print("No hay canciones")
        else:
            for i in self.canciones:
                print(f"{i.titulo}")