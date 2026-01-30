gasolina = input("¿Desea gasolina premium o normal? ").lower()

lts = float(input("cantidad de litros: " ))

precios = {
    "premium": 30,
    "normal": 20
}

if gasolina in precios:
    cuenta = lts * precios[gasolina]
    if lts >= 50:
        cuenta -= 0.10 
    print(f"Total a pagar por {lts} litros de {gasolina}: ${cuenta}")
else:
    print("No existe.")