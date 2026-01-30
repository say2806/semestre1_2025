slr = input("Ingrese su salario anual. ")

slr= float(slr)
tasa=0
slro=0
if slr < 10000:
    print("No paga impuestos. ")
if slr>= 10000 and slr<= 20000:
    slro= slr*0.05
    tasa="5 %"
elif slr>=20000 and slr<=35000:
    slro= slr*0.10
    tasa="10 %"
elif slr>=35001 and slr<=60000:
    slro= slr*0.15
    tasa="15 %"
elif slr >=60001:
    slro= slr*0.20  
    tasa="20 %"
else:    
    print("Valor no encontrado. ")

print("-----RESUMEN DE IMPUESTOS-----")    

print(f"Su salario anual es de {slr} .")
print(f"Se aplico una tasa de impuesto de {tasa} .")
print(f"Su salario neto es de {slr - slro} .")
print(f"El valor de impuesto a pagar es de {slro} .")  