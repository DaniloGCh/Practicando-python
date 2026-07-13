#Autor: Danilo Gonzalez Chavez

#region FRUTAS
lista = ["naranja","durazno","tunas","manzanas","platanos"]
#print(lista)
precio = [250,200,350,250,300]
#print(precio)
precio_t = 0
c_frutas = [0]*len(lista)
print(c_frutas)
while(True):
    for i in range (len(lista)):
        print("-------")
        print(i+1, lista[i], "$",precio[i] ,c_frutas[i])
    opc = int(input("ingrese su opcion de compra: >> "))-1
    if opc == 0:
        print("compra naranjas $", precio[opc])
        print("")
    elif opc == 1:
        print("compra durazno $", precio[opc])
        print("")
    elif opc == 2:
        print("compra tuna $", precio[opc])
        print("")
    elif opc == 3:
        print("compra manzana $", precio[opc])
        print("")
    elif opc == 4:
        print("compra platanos $", precio[opc])
        print("")
    elif opc == -1:
        print("salir")
        break
    c_frutas[opc] += 1
    print(c_frutas)
    
    
    precio_t += c_frutas[opc] *precio[opc]

    
    comprar_mas = int(input("Quieres comprar mas frutas [1]si/[2]no : "))
    if comprar_mas == 1:
        print("\n")
    else:
        print("finaliza la compra\n")
        break

print("*******Total compra $",precio_t,"**********")
#endregion