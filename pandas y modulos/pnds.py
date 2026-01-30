import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------

datos = {
    "Demonio": ["Imp", "Cacodemon", "Baron", "Revenant"],
    "Vida": [100, 250, 500, 200]
}

df = pd.DataFrame(datos)

print("=== Tabla de enemigos de DOOM (DataFrame) ===")
print(df)

# ------------------------------------------

print("\n=== Estadísticas básicas ===")
print(df.describe())

vida_promedio = df["Vida"].mean()
print(f"\nVida promedio de los enemigos: {vida_promedio:.2f}")

# Ordenar de mayor a menor vida
df_ordenado = df.sort_values(by="Vida", ascending=False)
print("\n=== Ordenados por mayor vida ===")
print(df_ordenado)

# ------------------------------------------

plt.figure(figsize=(8, 5))
plt.bar(df["Demonio"], df["Vida"])
plt.title("Vida de los enemigos (DOOM)")
plt.xlabel("Enemigo")
plt.ylabel("Puntos de Vida")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.show()