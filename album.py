class Album:
    def __init__(self,titulo, anio, cancion):
        self.titulo = titulo
        self.anio = anio
        self.cancion = cancion

    def agregar_cancion(self):
        print(f"")

    def mostrar_album(self):
        print(f"Titulo del album: {self.titulo}")
        print(f"Año: {self.anio}")
        print(f"Cancion: {self.cancion}")
