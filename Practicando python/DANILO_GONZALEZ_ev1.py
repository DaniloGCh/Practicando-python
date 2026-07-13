#Autor: Danilo Gonzalez Chavez

color_ov = ["Negro","Blanco","Morado","Verde","Amarillo","Rojo"]
precio = [800, 1200, 3000, 2670, 1500, 3410]
lobo = 0
ov_negra = 0
ov_blanca = 0
ov_morado = 0
ov_verde = 0
ov_amarillo = 0
ov_rojo = 0
total_venta_negra = 0
total_venta_blanco = 0
total_venta_morado = 0
total_venta_verde = 0
total_venta_amarillo = 0
total_venta_rojo = 0

while (True):
    
# MOSTRAR LA LISTA DE OVEJAS 
    for i in range (len(color_ov)):
        print(i+1, color_ov[i],"$" ,precio[i])
    print("---------------------------------------------------")
    #contar ovejas
    opc_oveja = int(input("elija el color de oveja a contar : "))
    opc_oveja -= 1
    print("------------------------------------------------------")
    print ("haz ecogido", color_ov[opc_oveja])
    if opc_oveja == 0:
        ov_negra +=1
        total_venta_negra = precio[opc_oveja]* ov_negra
        print("hay", ov_negra, "negra")
        print("El valor de oveja negras es", total_venta_negra)
        print("------------------------------------------------------")
    elif opc_oveja == 1:
        ov_blanca +=1
        total_venta_blanco = precio[opc_oveja]* ov_blanca
        print("hay", ov_blanca, "blanca")
        print("El valor de oveja blanca es", total_venta_blanco)
        print("------------------------------------------------------")    
    elif opc_oveja == 2:
        ov_morado +=1
        total_venta_morado = precio[opc_oveja]* ov_morado
        print("hay", ov_morado, "morada")
        print("El valor de oveja morada es", total_venta_morado)
        print("------------------------------------------------------")
    elif opc_oveja == 3:
        ov_verde +=1
        total_venta_verde = precio[opc_oveja]* ov_verde
        print("hay", ov_verde, "verde")
        print("El valor de oveja verde es", total_venta_verde)
        print("------------------------------------------------------")  
    elif opc_oveja == 4:
        ov_amarillo +=1
        total_venta_amarillo = precio[opc_oveja]* ov_amarillo
        print("hay", ov_amarillo, "amarilla")
        print("El valor de oveja amarilla es", total_venta_amarillo)
        print("------------------------------------------------------")    
    elif opc_oveja == 5:
        ov_rojo +=1
        total_venta_rojo = precio[opc_oveja]* ov_rojo
        print("hay", ov_rojo, "rojo")
        print("El valor de oveja roja es", total_venta_rojo)
        print("------------------------------------------------------")

    conteo_total_ovejas = ov_negra+ov_blanca+ov_morado+ov_verde+ov_amarillo+ov_rojo
    print("Total de ovejas contadas", conteo_total_ovejas)
    print("---------------------------------------------------------------")
    # seguir_contando = int(input("QUIRES SEGUIR CONTANDO  [1]SI [2]NO : "))
    # if seguir_contando == 1:
    #     print("")
    # else:
    #     break
    
    #CONDICIONES DE CIERRE
    if ov_negra >= 6 and conteo_total_ovejas >= 10:
        print("Hay",ov_negra, "ovejas negras en el conteo" ,conteo_total_ovejas,". se cierra el conteo")
        break
    
    print("-------------------------------------------------------------")
    if  conteo_total_ovejas >= 10:
        mas_conteo = int(input("HAZ LLEGADO A LAS 10 OVEJAS EN UN GRUPO. QUIERES SEGUIR CONTANDO [1]si [2]no :"))
        if mas_conteo == 2:
            break
        else:
            print("EL CONTEO SIGUE")
            conteo_total_ovejas = 0
    if ov_rojo > 30:
        print("HAY 30 OVEJAS ROJAS SE CIERRA EL PROGRAMA")
        break

    lobo = int(input("VIENE UN LOBO ! [1]SI [2]NO : "))
    if lobo == 1:
        print("se cierra el conteo por amenaza de lobo")
        break

#AGREGAR EL VALOR DE CADA OVEJA CONTADA

print("VALOR",ov_negra ,"OVEJA NEGRA",total_venta_negra)

print("VALOR",ov_blanca, "OVEJA BLANCA",total_venta_blanco)
    
print("VALOR",ov_morado, "OVEJA MORADO",total_venta_morado)
    
print("VALOR",ov_verde, "OVEJA VERDE",total_venta_verde)
    
print("VALOR",ov_amarillo, "OVEJA AMARILLO",total_venta_amarillo)

print("VALOR",ov_rojo, "OVEJA ROJO",total_venta_rojo)

print("--------------------------------------------------------------------")

total_venta = total_venta_negra+total_venta_blanco+total_venta_morado+total_venta_verde+total_venta_amarillo+total_venta_rojo
print("EL TOTAL DE LA VENTA ES", total_venta)






