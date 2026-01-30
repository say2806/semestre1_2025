import pandas as pd # type: ignore
import matplotlib.pyplot as plt # pyright: ignore[reportMissingModuleSource]

data = {
    "Marca": ["Toyota", "Ford", "BMW", "Honda", "Audi"],
    "Caballos_de_Fuerza": [168, 290, 382, 180, 261],
    "Precio_USD": [27000, 35000, 61000, 28000, 50000]
}

df = pd.DataFrame(data)

df.to_csv("carros.csv", index=False)
print("✅ Archivo CSV 'carros.csv' creado exitosamente.\n")

print("📄 DATOS DEL CSV:")
print(df)

plt.figure()
plt.bar(df["Marca"], df["Caballos_de_Fuerza"])
plt.title("Caballos de Fuerza por Marca de Auto")
plt.xlabel("Marca")
plt.ylabel("Caballos de Fuerza")
plt.grid(axis="y", linestyle="--", alpha=0.6)

plt.savefig("grafica_carros.png")
print("\n📊 Gráfica guardada como 'grafica_carros.png'")

plt.show()