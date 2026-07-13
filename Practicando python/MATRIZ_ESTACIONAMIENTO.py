#Autor: Danilo Gonzalez Chavez

#region MATRIZ ESTACIONAMIENTO
##ESTACIONAMIENTO 5X5 ,VALOR 0 DESOCUPADO, 1 OCUPADO 
##PEDIR AL USUARIO DONDE SE QUIERE ESTACIONAR
import random
##Crear matriz de estacionamiento 
estacionamiento = []
nrofila = 0

for i in range(5):
    estacionamiento.append([0]*5)
#print(estacionamiento)
    
## LLenar la matriz
for f in range (5):
    for c in range (5):
        estacionamiento[f][c] = random.randint(0,1)
#print(estacionamiento)
        
#MOSTRAR MATRIZ
while True:
    print("******Opciones de estacionamiento********")
    print("valor 0 = estacionamiendo habilitado")
    print("valor 1 = estacionamiendo ocupado")
    for f in range (5):
        nrofila += 1
        print("fila",nrofila,"|", end= "\t")
        for c in range (5): 
            print(estacionamiento[f][c], end="\t")
        print(" ")

#SELECCIONAR EL LUGAR A ESTACIONAR
    fila = int(input("Selecciona la fila para estacionar: "))-1
    columna = int(input("Selecciona la columna para estacionar: "))-1

    if estacionamiento[fila][columna] == 0:
        print("***********Estacionamiento habilitado, puedes estacionar aqui*********")

    if estacionamiento[fila][columna] == 1:
        print("**********Estacionamiento ocupado, busca un nuevo lugar para estacionar**********")

    estacionamiento[fila][columna]= 1

    seguirestacionando = input("Quieres seguir estacionando: (s/n)")
    if seguirestacionando.lower() == "s":
        print("")
        nrofila = 0
    else:
        ("No se sigue estacionanado")
        break
nrofila = 0
print(" ")
print("Opciones de estacionamiento actualizada")    
for f in range (5):
        nrofila += 1
        print("fila",nrofila,"|", end= "\t")
        for c in range (5): 
            print(estacionamiento[f][c], end="\t")
        print(" ")
print(" ")
#endregion