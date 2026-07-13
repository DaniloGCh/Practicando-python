#Autor: Danilo Gonzalez Chavez

#CUAL ES EL TAMAÑO DEL GRUPO
tamaño_grupo = int(input("INGRESE EL TAMAÑO DEL GRUPO DE OBEJAS COMO NUMERO ENTERO: "))

ovejas_blancas = 0
ovejas_negras = 0
contador = 0


#PREGUNTAR EL COLOR
while (True):
    color_obeja = input("INGRESA EL COLOR DE LA OBEJA (B/N): ")
    if color_obeja.lower() == "b":
        ovejas_blancas += 1
        print(ovejas_blancas)
    elif color_obeja.lower() == "n":
        ovejas_negras += 1
        print(ovejas_negras)
    else:
        print("NO HAY DE ESE COLOR")
        continue

    contador += 1
    if contador % tamaño_grupo == 0:
       
        if ovejas_blancas > ovejas_negras:
            print("HAY MAS OVEJAS BLANCAS QUE NEGRAS EN ESTE GRUPO. LA CUENTA CONTINUA |", ovejas_blancas,"BLANCAS", ovejas_negras,"NEGRAS")
        if ovejas_negras > ovejas_blancas:
            print("HAY MAS OVEJAS NEGRAS QUE BLANCAS EN ESTE GRUPO. SE DETIENE LA CUENTA. |", ovejas_negras, "NEGRAS", ovejas_blancas,"BLANCAS")
            break
       
total_ovejas = contador
porcentaje_blancas = (ovejas_blancas / total_ovejas) * 100
porcentaje_negras = (ovejas_negras / total_ovejas) * 100

print ("OVEJAS BLANCAS",porcentaje_blancas, "%")
print("OVEJAS NEGRAS",porcentaje_negras, "%")
    
