#Autor: Danilo Gonzalez Chavez

#region Matriz Buss con numpy
# COMPRAR ASIENTOS DE BUS
#pip install numpy
import numpy as np

nro_fila = 0
asiento = 0

##VISTA DE LA MATRIZ
vistabus = np.empty((10, 4), dtype=object)
#print(vistabus)
##ASIGNAR VALORES A LA MATRIZ
for f in range(10):
    for c in range(4):
        asiento += 1
        vistabus[f][c] = asiento
print("")
#print(vistabus)

#mostrar matriz 
while True:
    print("*ASIENTOS DE CINE DISPONIBLE*\n")
    for f in range(10):
        nro_fila += 1
        print("Fila",nro_fila,"|", end="\t")
        for c in range(4):
            print(vistabus[f][c], end="\t")
        print(" ")

#SELECCIONAR EL ASIENTO 
    try:
        fila = int(input("Selecciona la fila de tu asiento: "))-1
        columna = int(input("selecciona la columna de tu asiento: \n"))-1

        if vistabus[fila][columna] == "X":
            print("Asiento no disponible, ingresa uno nuevamente\n")
            nro_fila = 0
        else:
            print("Asiento reservado")
            nro_fila = 0
            

        vistabus[fila,columna] = "X"
        print(vistabus)
    except IndexError:
        print("")
        print("""Selecciona la fila que desas con valores del 1 al 10\nSelecciona la columna nuevamente utilizando valores del 1 al 4\nPara seleccionar tu numero de asiento""")
        print("")

    otro_asiento = input("Quieres seleccionar otro asiento(s/n) :")
    if otro_asiento.lower() == "s":
        print("Selecciona el otro asiento ")
        nro_fila = 0
    elif otro_asiento == "n":
        print("Haz salido del sistema, que tengas buen dia :D")
        break
    else:
        print("Debes reponder si(s) o no(n)")
        otro_asiento = input("Quieres seleccionar otro asiento(s/n) :")
        if otro_asiento.lower() == "s":
            print("Selecciona el otro asiento ")
            nro_fila = 0
        elif otro_asiento == "n":
            print("Haz salido del sistema, que tengas buen dia :D")
            break
        else:
            print("Debes reponder si(s) o no(n)")
            otro_asiento = input("Quieres seleccionar otro asiento(s/n) :")
            if otro_asiento.lower() == "s":
                print("Selecciona el otro asiento ")
                nro_fila = 0
            elif otro_asiento == "n":
                print("Haz salido del sistema, que tengas buen dia :D")
                break
            else:
                print("haz ingresado muchas veces una respuesta no valida, haz salido del sistema, que tengas un buen dia :D")
                break
#endregion