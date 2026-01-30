def mostar_lista():
 print("Ingrese lo que desea hacer (numeros enteros)")
 print("1. promediar calificaciones. ")
 print("2. sacar salario diario. ")
 print("3. conversion de temperatura. ")
 print("4. close. ")

print("Ingrese lo que desea hacer (numeros enteros)")
print("1. promediar calificaciones. ")
print("2. sacar salario diario. ")
print("3. conversion de temperatura. ")
print("4. close. ")
opcion = int(input("Opcion: "))

with open("resultados.txt", "a", encoding="utf-8") as archivo:
    while opcion != 4:
        if opcion == 1:
            n = int(input("Ingrese el numero de calificaciones a promediar: "))
            suma = 0
            for i in range(n):
                calificacion = float(input(f"Ingrese la calificacion {i+1}: "))
                suma += calificacion
            promedio = suma / n
            resultado = f"El promedio de las calificaciones es: {promedio:.2f}\n"
            print(resultado.strip())
            archivo.write(resultado)
        elif opcion == 2:
            salario_mensual = float(input("Ingrese su salario mensual: "))
            dias_laborales = int(input("Ingrese el numero de dias laborales en el mes: "))
            salario_d = salario_mensual / dias_laborales
            resultado = f"Su salario diario es: {salario_d:.2f}\n"
            print(resultado.strip())
            archivo.write(resultado)
        elif opcion == 3:
            celsius = float(input("Ingrese la temperatura en grados Celsius: "))
            fahrenheit = (celsius * 9/5) + 32
            resultado = f"La temperatura en grados Fahrenheit es: {fahrenheit:.2f}\n"
            print(resultado.strip())
            archivo.write(resultado)
        else:
            print("Opcion no valida. Intente de nuevo.")
        print("\nIngrese lo que desea hacer (numeros enteros)")
        print("1. promediar calificaciones. ")
        print("2. sacar salario diario. ")
        print("3. conversion de temperatura. ")
        print("4. close. ")
        opcion = int(input("Opcion: "))