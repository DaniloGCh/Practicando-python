#Autor: Danilo Gonzalez Chavez

pizzas = ["Pizza Queso","Pizza Vegetariana","Pizza Pepperoni","Pizza Pollo BBQ"]
precio = [6500,6000,8000,7500]
tiempo_preparacion = [20,15,20,25]
oficio = ["Estudiantes","Profesores","Auxiliares"]
total = 0
cantidad_pedidos = 0

#mostrar lista de las pizzas--------------------------------------------------------------
def mostrarlistaspizzas (pizzas:list):
    for p in range (len(pizzas)):
        print(p+1,".","PIZZA: ",pizzas[p],"|$",precio[p], "|Tiempo:",tiempo_preparacion[p])
   
#seleccionar la pizza-------------------------------------------------------
def selecionarlapizza (opc_pizza:int): 
    if opc_pizza >= 0:
        print("Haz seleccionado :",pizzas[opc_pizza])
        print("Tiene un precio de: $", precio[opc_pizza])      

#mostrar oficios------------------------------------------------------
def MostrarOficios (oficio:list):
    print("Aplicar descuentos")
    for d in range(len(oficio)):
        print("Oficio: ",d+1,oficio[d])

#opc descuento--------------------------------------------------
def ElijeOficio (opc_oficio:int):
    if opc_oficio == 0:
        print("Tienes un descuento de un 20%")
        print("Total: $",total)
        print("descuento de: ", total*0.2)
        print("Total con descuento $", total -(total*0.2)) 
    elif opc_oficio == 1 and cantidad_pedidos >= 2:
        print("Tienes un descuento de un 15%")
        print("Total: $",total)
        print("descuento de: ", total*0.15)
        print("Total con descuento $", total -(total*0.15)) 
    elif opc_oficio == 1:
        print("No tienes descuento")
        print("Total a pagar: $",total)
    elif opc_oficio == 2:
        print("Tienes un descuento de un 1% por cada minuto de preparacion")
        print("Total: $",total)
        print("descuento de: ", total*0.01)
        print("Total con descuento $", total -(total*0.01*tiempo_preparacion[opc_pizza])) 


#ZONA DE EJECUCION DEL CODIGO---------------------------    
while True:
    cantidad_pedidos +=1
    print("PEDIDO: ",cantidad_pedidos)
    if cantidad_pedidos >= 15:
        print("LA PIZZERIA SE CIERRA")
        break
    if total >= 200_000:
        print("LA PIZZERIA SE CIERRA")
        break   
    mostrarlistaspizzas(pizzas)
    opc_pizza = int(input("selecciona la pizza que quieres comprar: "))-1       
    selecionarlapizza(opc_pizza) 
    #PRECIO COMPRA---------------------------------------------------
    total += precio[opc_pizza]
    print(total)
    #pedir otra pizza---------------------------------------------------------
    otro_pedido = input("Otro pedido (s/n):")
    if otro_pedido.lower() == "s":
        print("selecciona tu otra pizza")
    elif otro_pedido.lower() == "n":
        print("No llevas mas pizzas")
        break
print(" ")
MostrarOficios(oficio)
opc_oficio = int(input("INGRESA TU OFICIO PARA EL DESCUENTO: "))-1
ElijeOficio(opc_oficio)
#ZONA DE EJECUANCION DEL CODIGO-----------------------------------------------















