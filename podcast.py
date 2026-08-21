from contenido import Contenido

class Podcast(Contenido):
    def __init__(self, titulo, duracion,categoria,numero_episodio):
        super().__init__(titulo, duracion)
        self.categoria = categoria
        self.numero_episodio = numero_episodio

    def reproducir(self):
        super().reproducir()
        print(f"reproduciendo podcast:{self.categoria}")
        print(f"Episodio:{self.numero_episodio}")
    def mostrar_informacion(self):
         super().mostrar_informacion()
         print(f"reproduciendo podcast:{self.categoria}")
         print(f"Episodio:{self.numero_episodio}")