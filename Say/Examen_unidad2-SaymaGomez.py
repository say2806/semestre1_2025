print("----------Tienda de videojuegos---------")
print("1. Registrar venta.")
print("2. Mostrar ventas.")
print("3. Salir.")
opcion = int(input("Opción: "))

with open("ventas.txt", "a", encoding="utf-8") as archivo:
    while opcion != 3:
        if opcion == 1:
            print("\n----------Lista de videojuegos---------")
            print("1. The Legend of Zelda: Breath of the Wild - $599.99")
            print("2. Super Mario Odyssey - $499.99")
            print("3. Animal Crossing: New Horizons - $399.99")
            print("4. Minecraft - $299.99")
            print("5. Mario Kart 8 Deluxe - $499.99")
            print("6. Call of Duty: Modern Warfare - $599.99")
            print("7. Skyrim - $199.99")
            print("8. Red Dead Redemption 2 - $599.99")
            print("9. Hogwarts Legacy - $699.99")
            print("10. Cyberpunk 2077 - $399.99")

            total_compra = 0
            detalle_venta = "\nNueva venta:\n"

            continuar = "si"
            while continuar.lower() == "si":
                num_juego = int(input("Seleccione el número del videojuego (1-10): "))

                if num_juego == 1:
                    nombre = "The Legend of Zelda: Breath of the Wild"
                    precio = 599.99
                elif num_juego == 2:
                    nombre = "Super Mario Odyssey"
                    precio = 499.99
                elif num_juego == 3:
                    nombre = "Animal Crossing: New Horizons"
                    precio = 399.99
                elif num_juego == 4:
                    nombre = "Minecraft"
                    precio = 299.99
                elif num_juego == 5:
                    nombre = "Mario Kart 8 Deluxe"
                    precio = 499.99
                elif num_juego == 6:
                    nombre = "Call of Duty: Modern Warfare"
                    precio = 599.99
                elif num_juego == 7:
                    nombre = "Skyrim"
                    precio = 199.99
                elif num_juego == 8:
                    nombre = "Red Dead Redemption 2"
                    precio = 599.99
                elif num_juego == 9:
                    nombre = "Hogwarts Legacy"
                    precio = 699.99
                elif num_juego == 10:
                    nombre = "Cyberpunk 2077"
                    precio = 399.99
                else:
                    print("Número inválido, intente de nuevo.")
                    continue

                cantidad = int(input(f"Ingrese la cantidad de '{nombre}' que desea comprar: "))
                subtotal = precio * cantidad
                total_compra += subtotal
                detalle_venta += f"{nombre} - Cantidad: {cantidad}, Subtotal: ${subtotal:.2f}\n"

                continuar = input("¿Desea agregar otro videojuego? (si/no): ")

            descuento = 0
            if total_compra > 1000:
                descuento = total_compra * 0.10
                total_compra -= descuento
                print(f"\nSe aplicó un 10% de descuento (${descuento:.2f})")

            detalle_venta += f"Descuento: ${descuento:.2f}\nTotal final: ${total_compra:.2f}\n"
            print(f"\nEl total de su compra es: ${total_compra:.2f}")
            archivo.write(detalle_venta)

        elif opcion == 2:
            leer_archivo = open("ventas.txt", "r", encoding="utf-8")
            ventas = leer_archivo.read()
            leer_archivo.close()
            if ventas.strip() == "":
                print("No hay ventas registradas.")
            else:
                print("\n----- Ventas Registradas -----")
                print(ventas)

        else:
            print("Opción no válida. Intente de nuevo.")

        print("\n----------Tienda de videojuegos---------")
        print("1. Registrar venta.")
        print("2. Mostrar ventas.")
        print("3. Salir.")
        opcion = int(input("Opción: "))

print("Saliendo del programa.")