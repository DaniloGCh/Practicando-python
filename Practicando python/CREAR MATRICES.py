#Autor: Danilo Gonzalez Chavez

# region CREAR MATRICES
#CREAR MATRIZ
import random
#LLENAR MATRIZ
matriz = []
filas = int(input("ingresa las cantidad de filas: "))
columnas = int(input("ingresa las cantidad de columnas: "))

for f in range(filas):
    for c in range(columnas):
        matriz.append([0]*columnas)
        #print(matriz)
#LLENAR MATRIZ CON NUMEROS ALEATORIOS
for f in range(filas):
    for c in range(columnas):
        matriz[f][c] = random.randint(1, 100)
        #print(matriz)

#mostrar matriz
for f in range(filas):
    for c in range(columnas):
        print(matriz[f][c], end= "\t")
    print("")
# endregion
