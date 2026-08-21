class Contenido:
    def __init__(self,titulo,duracion):
        self.titulo = titulo
        self.duracion = duracion

    def reproducir(self):
        print(f"Reproduciendo....")

    def mostrar_informacion(self):
        print("\n------Info------")
        print(f" Titulo:{self.titulo}")
        print(f"Duracion{self.duracion}")