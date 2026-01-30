# ...existing code...
print("-------------------------------------------------------------------------------------")
print("| NISSAN      |  FORD           | CHEVROLET    |  DODGE             |  HONDA        |")
print("-------------------------------------------------------------------------------------")
print("| GT-R (R35)  |  MUSTANG        | CAMARO ZL1   |  CHALLENGER SRT    |  CIVIC TYPE R |")
print("| 370Z        |  GT             | CAMARO SS    | CHALLENGER DEMON   |  NSX          |")
print("| SILVIA      |  FOCUS RS       | CORVETTE     | CHALLENGER R/T     |  S2000        |")
print("| GT-R (R34)  |  MUSTAN SHELBY  | CORVETTE Z06 |  CHARGER SRT       |  PRELUDE SIR  |")

carros = {
    "GTR-R34": 4000000,
    "GTR-R35": 4500000,
    "370Z": 900000,
    "SILVIA": 450000,
    "MUSTANG": 5000000,
    "GT": 200000,
    "FOCUS RS": 230000,
    "SHELBY": 450000,
    "CAMARO ZL1": 6000000,
    "CAMARO SS": 5500000,
    "CORVETTE": 7000000,
    "CORVETTE Z06": 8000000,
    "CHALLENGER": 6500000,
    "CHALLENGER DEMON": 9000000,
    "CHALLENGER R/T": 6000000,
    "CHARGER SRT": 7500000,
    "CIVIC TYPE R": 1200000,
    "NSX": 8000000,
    "S2000": 1000000,
    "PRELUDE SIR": 850000 
}

carro = input("Seleccione la marca de carro que desee: ").lower()

if carro == "nissan":
    print("Usted tiene estas opciones disponible : ")
    print("GTR-R34 | GTR-R35 | 370Z | SILVIA")
elif carro == "ford":
    print("Usted tiene estas opciones disponible : ")
    print("MUSTANG | GT | FOCUS RS | SHELBY")
elif carro == "chevrolet":
    print("Usted tiene estas opciones disponible : ")
    print("CAMARO ZL1 | CAMARO SS | CORVETTE | CORVETTE Z06")    
elif carro == "dodge":
    print("Usted tiene estas opciones disponible : ")
    print("CHALLENGER | CHALLENGER DEMON | CHALLENGER R/T | CHARGER SRT")  
elif carro == "honda":
    print("Usted tiene estas opciones disponible : ")
    print("CIVIC TYPE R | NSX | S2000 | PRELUDE SIR")      
else:
    print("No hay disponible en este momento.")

cuenta = 0
n = int(input("¿Cuántos modelos desea cotizar? "))

i = 0
while i < n:
    car = input(f"Modelo que desea {i+1}: ").upper()
    if car in carros:
        cuenta += carros[car]
    else:
        print("No está disponible.")
    i += 1

print(f"Total a pagar: ${cuenta}")