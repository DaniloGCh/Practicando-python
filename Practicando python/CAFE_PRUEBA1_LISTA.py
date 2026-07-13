#Autor: Danilo Gonzalez Chavez

#lista bidimencional

cafes = [["MokkaMint",3500],["Vainilla",3000],["Normal",2500],["3 Leches",4000]]
agre = [["Crema",500],["Canela",700],["Chocolate",700],["Chispas Chocolate",1000],["Coco rallado",200]]
tam = [["Chico",0],["Mediano",1000],["Grande",1500],["JUMBO XXMEGAL",10_000]]
precio_total = 0

print("Seleccione cafe")
for i in range(len(cafes)):
    print(i+1,cafes[i][0],"$",cafes[i][1])
op = int(input(">> "))
op -= 1

precio_total = cafes[op][1]
print(f"Precio total: ${precio_total}\n") # aqui imprimo el precio del cafe

print("Seleccione tamaño")
for i in range(len(tam)):
    print(i+1,tam[i][0],"$",tam[i][1])
op = int(input(">> "))
op -= 1

precio_total += tam[op][1]
print("El costo es: $",precio_total)

print("Desea agregado?")
for i in range(len(agre)):
    print(i+1,"Agregar: ",agre[i][0],"$",agre[i][1])
    op = int(input("1.si  2.no || >>"))
    if (op == 1):
        precio_total += agre[i][1]

print("El costo es: $",precio_total)
print("Gracias por su compra")
