#Promediar calificaciones
Nombre = input("¿Cual es su nombre? ")

Materias = int(input("¿Cuantas materias esta cursando? "))

cont = 0
cali_final = 0

while cont < Materias:

  calificacion = float (input(f"Ingrese la calificacion de la materia {cont + 1} "))
  cali_final += calificacion
  cont += 1 
 
  promedio = cali_final / Materias

print(f"El alumno ",Nombre," cuenta con una calificacion final de : " , promedio)
 

