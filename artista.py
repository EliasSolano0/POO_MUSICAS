class Artista:
    def __init__(self, nombre, genero):
        self.nombre = nombre
        self.genero = genero
        self.canciones = []

    def agregar_cancion(self, cancion):
        self.canciones.append(cancion)
        print(f"La cancion {self.titulo} fue asociada al artista {self.nombre}")

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Genero: {self.genero}")
        print("Canciones: ")

        if len(self.canciones) == 0:
            print(f"El artista no tiene canciones registradas.")
        else:
            for cancion in self.canciones:
                print(f"El artista tiene las canciones: {cancion.titulo}")