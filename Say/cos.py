np = int(input("Ingrese un número positivo entero: "))

if np > 0:
    print(f"Números primos hasta {np}:")
    for num in range(2, np + 1):  
        primo = True
        for i in range(2, num):
            if num % i == 0:
                primo = False
                break
        if primo:
            print(num, end=" ")
else:
    print("Su número no es un entero positivo.")