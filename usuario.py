from playlist import Playlist
class Usuario(Playlist):
    def __init__(self,nombre,correo,premium):
        self.nombre = nombre
        self.correo = correo
        self.premium = premium
        self.lista = []

    def crear_playlist(self,nombre,descripcion):
        etiqueta = Playlist(nombre,descripcion)
        return etiqueta

    def mostrar_informacionU(self):
        print("\n---INFORMACION DE USUARIO---")
        print(f"Nombre:{self.nombre}")
        print(f"Correo:{self.correo}")
        if self.premium == False:
            print("Cuenta:Gratis")
        else:
            print("Cuenta:premium")
        print("Playlist:")

        if len(self.lista) == 0:
            print("No hay plalist creadas")
        else:
            for i in self.lista:
                print(f"{i.nombre}")

    def agregar_playlist(self,playlist):
        self.lista(playlist)