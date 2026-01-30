cuenta = 0
platillos = 0
opcion = "si"

while opcion.lower() == "si":
    print("\n====== MENU DEL DIA ========")
    print("|1. Sushi..........\t$200|")
    print("|2. Pizza..........\t$199|")
    print("|3. Hamburguesa....\t$120|")
    print("|4. Tacos..........\t$50 |")
    print("|5. Refresco.......\t$30 |")
    print("|6. Postre.........\t$100|")
    print("============================")

    mn = int(input("Seleccione el número del platillo que desea: "))

    if mn == 1:
        precio = 200
        nombre = "Sushi"
    elif mn == 2:
        precio = 199
        nombre = "Pizza"
    elif mn == 3:
        precio = 120
        nombre = "Hamburguesa"
    elif mn == 4:
        precio = 50
        nombre = "Tacos"
    elif mn == 5:
        precio = 30
        nombre = "Refresco"
    elif mn == 6:
        precio = 100
        nombre = "Postre"
    else:
        print("Opción no válida.")
        continue

    cantidad = int(input(f"¿Cuántos {nombre} desea?: "))
    total = precio * cantidad

    print(f"Agregado: {cantidad} {nombre}(s) = ${total}")
    cuenta += total
    platillos += cantidad

    opcion = input("\n¿Desea pedir algo más? (si/no): ")

descuento = 0
if cuenta > 950:
    descuento = cuenta * 0.15
    cuenta -= descuento
    print(f"\nDescuento aplicado (15%): -${descuento:.2f}")
else:
    print("\nNo aplica descuento (debe gastar más de $950).")

iva = cuenta * 0.16
cuenta_con_iva = cuenta + iva
print(f"IVA (16%): +${iva:.2f}")

print("\n¿Desea dejar propina?")
tipo = input("Escriba 1(porcentaje) o 2(cantidad): ")

if tipo == "1":
    propina_por = float(input("¿Qué porcentaje desea dejar?: "))
    propina = cuenta_con_iva * (propina_por / 100)
elif tipo == "2":
    propina = float(input("¿Cuánto desea dejar?: "))
else:
    print("")
    propina = 0

total_final = cuenta_con_iva + propina

print("\n====== RESUMEN FINAL ======")
print(f"Platillos totales: {platillos}")
print(f"Subtotal: ${cuenta:.2f}")
print(f"IVA: ${iva:.2f}")
print(f"Propina: ${propina:.2f}")
print(f"TOTAL A PAGAR: ${total_final:.2f}")
print("Gracias por su compra. ¡Vuelva pronto!")
print("============================")