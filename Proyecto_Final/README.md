# Proyecto_Final — Mini RPG / Interfaz

Este proyecto contiene dos demos jugables:

- `juego.py` — un pequeño juego 2D con Pygame (exploración por casillas y enemigos).
- `interfaz_tk.py` — interfaz Tkinter para un mini-RPG por turnos que usa el módulo `rpg_core.py`.

Archivos nuevos relevantes:
- `rpg_core.py` — módulo con la lógica del RPG: clases `Character` / `Enemy`, `make_character`, `make_enemy`, demo de combate.
- `interfaz_tk.py` — interfaz gráfica Tkinter para crear personaje, atacar, usar pociones y ver el registro de combate.
- `Interfaz.py` — menú Pygame (actualizado) — ahora contiene un botón `RPG TK` que lanza `interfaz_tk.py` en un proceso nuevo.

Requisitos
----------
- Python 3.8+ (probado en 3.13)
- pygame (solo si quieres ejecutar `juego.py` o `Interfaz.py`):

  pip install pygame

Cómo ejecutar
-------------
- Ejecutar la interfaz Pygame (menu / juego):

```powershell
python .\Interfaz.py
```

- Ejecutar el juego Pygame principal (si prefieres directamente):

```powershell
python .\juego.py
```

- Ejecutar la interfaz Tkinter (juego por turnos):

```powershell
python .\interfaz_tk.py
```

Notas
-----
- `interfaz_tk.py` usa `rpg_core.py` para la lógica del combate; crea un personaje y un enemigo, y permite acciones sencillas: `Atacar`, `Usar Heal Potion`, `Siguiente turno (Enemigo)`.
- La versión Pygame (`Interfaz.py` y `juego.py`) siguen siendo independientes; el botón `RPG TK` en el menú lanza la interfaz Tkinter en un proceso nuevo.

Si quieres que convierta el juego Pygame en una versión que integre más elementos del RPG por turnos o que haga persistencia de personajes, dime y lo hago. ¡Listo para ajustar o ampliar! 
