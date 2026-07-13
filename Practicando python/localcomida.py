#Autor: Danilo Gonzalez Chavezz

n_comida = ["Barros luco", "completo italiano", "churrasco italiano", "pan con huevo", "pan con queso"]
precio = [4000,2500,5000,2000,2000]
t_preparacion = [10,8,15,5,5]
compradores = ["Camionero", "Chofer de bus", "Constructora"]    
c_pedidos = 0
total = 0

while True:    
    try:

        for j in range (len(n_comida)):
            print(j+1,n_comida[j],"$", precio[j], t_preparacion[j], "min")

        if c_pedidos >=10:
            print("HAZ LLEGADO AL LIMITE DE PEDIDOS")
            break
        if total >= 40_000:
            print("No puedes llevar mas de 40.000 pesos")    
            break
        
        print("PARA SALIR DE LA COMPRA PRESIONA (0)")

        op = int(input("ingrese su opcion :"))
        op -= 1

        if op <= -1:
            print("-----------------------------------------")
            print("SALISTE DE LA COMPRA")
            break

        print("----------------------------------------")
        print ("HAZ ELEGIDO",n_comida[op])
        print ("tiene un precio de", precio[op])
        print ("estara listo en", t_preparacion[op], "min" )
        print("--------------------------------------------")

        c_pedidos += 1 
        print("llevas", c_pedidos, "pedidos")
        print("----------------------------------------------")

        total += precio[op]
        print("llevas un total de  $ ", total)
        print("---------------------------------------")

        pedirmas = int(input("quieres pedir mas  (1)SI  (2)NO: "))
        if pedirmas == 2:
            break
            
    except IndexError:
        print("HAZ SALIDO DEL RANGO. VUELVE A INTENTARLO")        
    except ValueError:
        print("INGRESA UN VALOR NUMERICO DEL 1 AL 5. VUELVE A INTENTARLO")  
    
print("---------------------------------------")
print("Tienes que pagar un total de", total) 
print("------------------------------------")

print("QUE COMPRADOR ERES")

for i in range (len(compradores)):
    print(i+1, compradores[i])
print("---------------------------------------------")   
print("SI HAZ SALIDO DE LA COMPRA PRESIONA (0) PARA TERMINAR")

try:
    comprador = int(input("ingrese el tipo de comprador : "))
    comprador -= 1

    if comprador <=-1:
        print("----------------------------------------------")
        print("SALISTE DEL SISTEMA.")

    if comprador == 0:
        print("tienes un descuneto 20% ") 
        print("descuento: ", total*0.20)
        print("PRECIO CON DESCUENTO ES", total - (total *0.20))

    elif comprador == 1 and c_pedidos >= 3 :
        print("Tienes un descuento de 30%")
        print("descuento: ", total*0.30)
        print("PRECIO CON DESCUENTO ES", total -(total *0.30))

    elif comprador == 1:
         print("NO TIENES DESCUENTO")
         print("DEBES CANCELAR $", total)

    elif comprador == 2:
        print("TIENES UN DESCUENTO DE UN 25% POR CADA 5 MINUTO DE PREPARACION")
        print("descuento: ", (total*0.02)*t_preparacion[op])
        print("PRECIO CON DESCUENTO ES", total -(total*0.02*t_preparacion[op]))
        
except ValueError:
    print("INGRESA UN VALOR NUMERICO")

