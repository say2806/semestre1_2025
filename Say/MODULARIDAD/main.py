from MODULARIDAD.gestion import agregar_juego, mostrar_juegos, buscar_juego, eliminar_juego
from MODULARIDAD.archivos import guardar_juego, leer_catalogo


def mostrar_menu():
    print("\n MENU PRINCIPAL") 
    print("1. Agregar un videojuego")
    print("2. Mostrar catalogo")
    print("3 Buscar videojuego")
    print("4. Eliminar videojuego")
    print("5. Salir")
    
def main():
    catalogo = leer_catalogo() #Sirve para cargar el catalgo 
    
    while True:
        mostrar_menu()
        opcion = input("Eligue una opcion")
        
        if opcion == "1":
            juego = agregar_juego()
            catalogo.append(juego)
            guardar_juego(juego)
        elif opcion == "2":
            mostrar_juegos(catalogo)
            
         
        elif opcion == "3":
            nombre = input("Ingrese el nombre del juego")
            buscar_juego(catalogo, nombre)
            
        elif opcion =="4":
              nombre = input("Ingrese el nombre del juego a eliminar:")
              eliminar_juego(catalogo, nombre)     
        
        elif opcion == "5":
            print("Guardado existoso, Saliendo") 
            break
        else:
            print("Esa opcion no es correcta")  


if __name__ == "__main__":
    main()                        