#Autor: Danilo Gonzalez Chavez

#region JUEGO CAISTE EN EL HOYO CON MATRIZ
import random
ganados = 0
Perdidos = 0
#juego caiste en el hoyo 3x4
Matrizjuego = [[0,0,0,0],
               [0,0,0,0],
               [0,0,0,0]]
#print(Matrizjuego)

# Repeticion del juego max 5 veces
for repeticion in range (0,5):
    #for para filas
    for f in range (0,3):
        #for para columnas
        for c in range (0,4):
            #generar numeros aleatoreos
            numero = random.randrange(0,2) #generara un numero aleatorio entre 0 (incluido) y 2 (excluido)
            #asignar los numero a la matriz
            Matrizjuego [f][c] = numero
    #print(Matrizjuego)
    print(" ")
    #SELECCIONAR LA UBICACION
    print("Selecciona la posicion que crees que no haya un HOYO (solo existen 3 filas y 3 columnas)")
    fila = int(input("selecciona la fila: "))-1
    columna = int(input("selecciona la columna: "))-1
    # CONDICIONES 
    if Matrizjuego[fila][columna] == 1:
        print("No hay Hoyo, Ganaste")
        ganados += 1
        print(ganados)
    else:
        print("Caiste a un hoyo, Perdiste")
        Perdidos+= 1
        print(Perdidos)

    if ganados == 3:
        print("HAZ GANADO")
        break
    if Perdidos == 3:
        print("HAZ PERDIDO")
        break
print(" ")
#endregion