from contenido import Contenido
from cancion import Cancion
from podcast import Podcast
from artista import Artista

def main():
    print("-------------------------------")
    #Canciones
    cancion1 = Cancion("China", 5.02, "Reguetón")
    cancion2 = Cancion("Amanece", 3.12, "Trap")
    print("-------------------------------")
    #Artista
    artista = Artista("Anuel AA", "Reguetón") 
    print("-------------------------------")
    #Agregar cancion
    artista.agregar_cancion(cancion1)
    artista.agregar_cancion(cancion2)
    print("-------------------------------")
    artista.mostrar_informacion()

if __name__ == "__main__":
    main()