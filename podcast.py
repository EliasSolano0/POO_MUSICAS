from contenido import Contenido

class Podcast(Contenido):
    def __init__(self, titulo, duracion, categoria, numero_episodio):
        super().__init__(titulo, duracion)
        self.categoria = categoria
        self.numero_episodio = numero_episodio

    def reproducir(self):
        print(f"Se esta reproduciendo el podcast: {self.titulo}, en el capitulo {self.numero_episodio}")

    def mostrar_informacion(self):
        print(f"Titulo: {self.titulo}")
        print(f"Duracion: {self.duracion}")
        print(f"Categoria: {self.categoria}")
        print(f"Numero episodio: {self.numero_episodio}")
