cliente = input("Ingrese el nombre del cliente. ")
cuenta =0
print("albondigas: 200, "
     "soda : 30, "
     "cafe : 45, "
     "pizza: 99, "
     "hamburguesa: 110, ")
platillos = int(input("Ingrese la cantidad de platos y bebidas consumidas. "))

menu = {
    "albondigas": 200,
    "soda": 30,
    "cafe": 45,
    "pizza": 99,
    "hamburguesa": 110
}


for i in range(platillos):
     platillo = input(f"Ingrese el nombre del platillo {i+1}: ").lower()
     if platillo in menu:
        cuenta += menu[platillo]
     else:
        print(" Ese platillo no está en el menú, se omite.")

propina=cuenta*0.10
cf= propina + cuenta

print(f"Su cuenta es de {cuenta} pesos. ")
print(f"Nombre del cliente {cliente}. ")
print(f"Valor de peropina (10%) {propina}. ")
print(f"Cuenta + Propina: {cf }. ")