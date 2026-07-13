#Autor: Danilo Gonzalez Chavez

#region SUMAR FILA SUMAR COLUMNA DE MATRIZ
import random

matriz = []
n = int(input("ingresa el tamaño de la matriz  :"))
#CREAR MATRIZ
for i in range(n):
    matriz.append([0]*n)
print(matriz)
print("")

#DAR VALORES A LA MATRIZ
for f in range(n):
    for c in range(n):
        matriz[f][c] = random.randint(0,10)
print(matriz)
print("")

#MOSTRAR LAS FILAS Y COLUMNAS
for f in range(n):
    for c in range(n):
        print(matriz[f][c], end="\t")
    print(" ")

#SUMAR LAS FILAS 
sumafilas = []
sumacolumnas = []
suma = 0
for f in range(n):
    for c in range(n):
        suma = suma+matriz[f][c]
    sumafilas.append(suma)
    suma = 0
print("")
print("la suma de las filas es :\n", sumafilas)
#SUMAR COLUMNAS
for c in range(n):
    for f in range(n):
        suma = suma+matriz[f][c]
    sumacolumnas.append(suma)
    suma = 0
print("")
print("la suma de las columnas es :\n", sumacolumnas)

#endregion