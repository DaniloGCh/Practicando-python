#Autor: Danilo Gonzalez Chavez

#region COMPARA ASIENTO DE CINE
# Crear una compra de asientos de cine el cual va a tener 100 asientos

#CREAR MATRIZ
asiento = 0
nro_fila = 0
matrizcine = []
for i in range (10):
    matrizcine.append([0]*5)

#LLENAR CON VALORES LA MATRIZ
for f in range(10):
    for c in range(5):
        asiento = asiento+1
        matrizcine[f][c] = asiento
        
#MOSTRAR MATRIZ DEL CINE
while True:
    print("*ASIENTOS DE CINE DISPONIBLE*\n")
    for f in range(10):
        nro_fila += 1
        print("Fila",nro_fila,"|", end="\t")
        for c in range(5):
            print(matrizcine[f][c], end="\t")
        print(" ")

    #SELECCIONAR EL ASIENTO
    fila_asiento = int(input("ingresa la fila del asiento a comprar: "))-1
    col_asiento = int(input("ingresa la columna del asiento a comprar: "))-1

    if matrizcine[fila_asiento][col_asiento] == "AR":
        print("******ASIENTO NO DISPONIBLE******* INGRESA OTRA OPCION")
        nro_fila = 0
    else:
        print("ASIENTO RESERVADO")
        nro_fila = 0
        
    matrizcine[fila_asiento][col_asiento] = "AR"
    print("")

    print("Quieres otra reserva: ")
    otro_asiento = input("(s/n): ")
    if otro_asiento == "s":
        print("eliga el otro asiento: ")
    else:
        print("Se procede a cerrar la reserva")
        print("Sus asientos reservados son: ")
        
        print("")
        print("*ASIENTOS RESERVADOS*\n")
        for f in range(10):
            nro_fila += 1
            print("Fila",nro_fila,"|", end="\t")
            for c in range(5):
                print(matrizcine[f][c], end="\t")
            print(" ")
        break
    
#endregion