def agregar_juego():
    print("\n Agregar un juegO")
    nombre = input("Nobre del vidiejuego: ")
    genero = input ("Genero del jeugo:")
    plataforma = input("Plataforma: PC, XBOX, PLAY, ETC: ")
    
    return {"nombre": nombre, "genero": genero, "plataforma": plataforma}
    
def mostrar_juegos(catalogo): 
    if not catalogo:
        print("El  catalogo esta vacio")
    else:
        print("\n Catalgo de Videojuegos") 
        for i, j in enumerate(catalogo, start=1):
            print(f"{i}. {j['nombre']} | {j['genero']} | {j['plataforma']}")
            

def buscar_juego(catalogo, nombre):
    for j in catalogo:
        if j["nombre"].lower() == nombre.lower():
            print(f"Encontrado: {j['nombre']} ({j["genero"]}) - {j['plataforma']}")   
            return
    print("No se encontro el juego")
    
    

def eliminar_juego(catalogo, nombre):
    for i, j in enumerate(catalogo):
        if j["nombre"].lower() == nombre.lower():
            del catalogo[i]
            print(f" {nombre} ha sido eliminado del catalgo.")
            with open("catalogo.txt", "w") as archivo:
                for juego in catalogo:
                    archivo.write(f"{juego['nombre']},{juego['genero']},{juego['plataforma']}\n")
                    return
    print("No se ecnontor ese videojuego para poder eliminarlo.")                             