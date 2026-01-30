

def agregar_cancion(playlist, titulo, artista):
    cancion = {
        'titulo': titulo,
        'artista': artista
    }
    playlist.append(cancion)
    
def mostrar_playlist(playlist):
    print("Lista de reproduccion: ")
    if not playlist: 
        print("La playlist está vacía.")
    for i, cancion in enumerate(playlist, start=1):
        print(f"{i}. {cancion['titulo']} - {cancion['artista']}")

def buscar_cancion(playlist, titulo):
    for cancion in playlist:
        if cancion['titulo'].lower() == titulo.lower():
            print(f"Canción encontrada: {cancion['titulo']} - {cancion['artista']}")
            return
    print(f"Canción '{titulo}' no encontrada en la playlist.")

def eliminar_cancion(playlist, titulo):
    for cancion in playlist:
        if cancion['titulo'].lower() == titulo.lower():
            playlist.remove(cancion)
            print(f"Canción '{titulo}' eliminada de la playlist.")
            return
    print(f"Canción '{titulo}' no encontrada en la playlist.")        