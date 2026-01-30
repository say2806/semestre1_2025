def guardar_juego(juego):
    with open("catalogo.txt", "a") as archivo:
        archivo.write(f"{juego['nombre']},{juego['genero']}, {juego['plataforma']}\n")
    print(f"{juego['nombre']} agregado correctamente el juego.")
    
def leer_catalogo():
    catalogo = []
    try:
        with open ("catalogo.txt", "r") as archivos:
            for linea in archivos:
                nombre, genero, plataforma = linea.strip().split(",")
                catalogo.append({
                    "nombre": nombre,
                    "genero": genero,
                    "plataforma": plataforma
                })
        print("Catallog encontrado correctamente.")
    except FileNotFoundError:
        print("No se encontro ningun catalogo.")
    return catalogo                