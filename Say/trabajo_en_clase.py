import playlist

Lista =  [] 
while True:
    print("---🎵 MENU DE PLAYLIST 🎵---") 
    print("1. Agregar Canción")
    print("2. Mostrar Canciones")
    print("3. Buscar Canción")
    print("4. Eliminar Canción")
    print("5. Salir")
    opcion = int(input("Seleccione una opción (1-5): "))

    if opcion == 1:
            titulo = input("Ingrese el título de la canción: ")
            artista = input("Ingrese el nombre del artista: ")
            cancion = playlist.Agregar_Cancion(titulo, artista)
            print(f"Canción '{titulo}' de {artista} agregada a la playlist.")
    elif opcion == 2:
        playlist.Mostrar_Canciones(Lista)
    elif opcion == 3:
        nombre = input("Ingrese el título de la canción a buscar: ")
        resultado = playlist.Buscar_Cancion(Lista, nombre)
    elif opcion == 4:
        nombre = input("Ingrese el título de la canción a eliminar: ")
        playlist.Eliminar_Cancion(Lista, nombre)
    elif opcion == 5:
        print("Saliendo del programa. ¡Hasta luego!")
        break 
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")