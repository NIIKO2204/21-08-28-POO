from contenido import Contenido

class Cancion(Contenido):
    def __init__(self, titulo, duracion,genero):
        super().__init__(titulo, duracion)
        self.genero = genero

    # polomorfismo

    def reproducir(self):
        print(f"Reproduciendo....{self.titulo}")

    def mostrar_informacion(self):
            print("\n------Info------")
            print(f" Titulo:{self.titulo}")
            print(f"Duracion:{self.duracion}")
            print(f"Genero:{self.genero}")