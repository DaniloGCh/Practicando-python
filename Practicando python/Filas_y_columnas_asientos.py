#Autor: Danilo Gonzalez Chavez

#region CREANDO MATRIZ
## CREANDO MATRIZ
matriz = []
asiento = 0
nro_fila = 0
fila = 0
columna = 0
##CREAR BASE DE LA MATRIZ
def CrearMartriz (matriz:list):
    for i in range(4):
        matriz.append([0]*4)

##AGREGAR VALORES A LA MATRIZ
def AgregarValores (asiento:int):
    print("")
    for f in range(4):
        for c in range(4):
            asiento += 1
            matriz[f][c] = asiento

##MOSTRAR MATRIZ
def MostrarMatriz (nro_fila): 
    print("******ASIENTOS DISPONIBLES******\n")
    for f in range (4):
        nro_fila += 1
        print("Fila", nro_fila, end="\t|")
        for c in range (4):
            print(matriz[f][c], end="\t")
        print("")
       
##SELECCIONAR UN ASIENTO
def SelectAsiento (fila:int, columna:int):
    print(" ")
    fila = int(input("ingresa la fila del asiento : "))-1
    columna = int(input("ingresa la columna del asiento : "))-1
    ##CONDICIONES
    print("")
    if matriz[fila][columna] == "RE":
        print("*********Asieto reservado, elije otro porfavor***********")
    else:
        print("***ASIENTO DISPONIBLE, QUEDA RESERVADO***")

    matriz[fila][columna] = "RE"
    print(" ")

##MATRIZ EN DEF
CrearMartriz (matriz)
AgregarValores(asiento)
while True:
    MostrarMatriz (nro_fila)
    SelectAsiento(fila,columna)
#endregion 
