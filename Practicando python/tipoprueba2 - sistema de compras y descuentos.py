#Autor: Danilo Gonzalez Chavez

dias = ["lunes","martes","miercoles","jueves","viernes","sabado","domingo"]

producto = ["CatChow","DogChow","CasuarioChow","Pelota de tenis para morder","Collar para tejones"]

precio = [2500,2500,4000,1000,12250]

stock = [4,3,4,10,1]

total_ganancia = 0


# recorrer los dias
for d in dias:

    if sum(stock) <= 0:
        print("No hay stock disponible")
        break

    print("\n================================")
    print("Hoy dia es:", d)
    print("Hay clientes para hoy")

    hay_clientes = input("(si/no): ").lower()


    if hay_clientes == "no":
        continue


    while True:

        print("\n***********************************")
        nombre_c = input("Ingresa el nombre del cliente: ")
        t_animal = input("Que animal es: ").lower()
        print("***********************************")


        total_cliente = 0


        # compra del cliente
        while True:

            print("\nEstos son los productos disponibles")
            print("************************************")


            for i in range(len(producto)):
                print(i, producto[i], "$", precio[i], "| stock:", stock[i])


            try:
                opc = int(input("Ingresa tu opcion: "))


                if opc < 0 or opc >= len(producto):
                    print("Producto inexistente")
                    continue


                cantidad = int(input("Elija la cantidad que quiere: "))


                if cantidad <= 0:
                    print("La cantidad debe ser mayor a 0")
                    continue


                if cantidad > stock[opc]:
                    print("No existe suficiente stock")
                    print("Stock disponible:", stock[opc])
                    continue


            except ValueError:
                print("Ingrese solamente números")
                continue



            print("\n**********************************")
            print("Producto seleccionado:", producto[opc])
            print("Cantidad:", cantidad)
            print("**********************************")


            # descontar stock
            stock[opc] -= cantidad


            # sumar compra
            subtotal = cantidad * precio[opc]

            total_cliente += subtotal


            print("Subtotal producto:", subtotal)
            print("Total acumulado cliente:", total_cliente)


            seguir = input("\n¿Quiere seguir comprando? <si> <no>: ").lower()


            if seguir == "no":
                break



        # aplicar descuentos al total completo

        descuento = 0


        if d == "lunes":

            if t_animal in ["gato","perro","erizo","ornitorrinco"]:

                print("Tiene un descuento del 20%")
                descuento = 0.20



        elif d == "miercoles":

            if total_cliente > 30000:

                print("Tiene un descuento del 15% por compra superior a $30.000")
                descuento = 0.15



        elif d == "viernes":

            if t_animal in ["jirafas","cocodrilos","hurones","casuarios","conejo"]:

                print("Tiene un descuento del 20%")
                descuento = 0.20



        elif d == "domingo":

            if t_animal in ["conejo","cuyis","liebre","suricatas","tejones"]:

                if total_cliente > 40000:

                    print("Tiene un descuento del 25% por compra superior a $40.000")
                    descuento = 0.25



        if descuento > 0:

            monto_descuento = total_cliente * descuento

            total_cliente = total_cliente - monto_descuento

            print("Descuento aplicado:", monto_descuento)



        print("\n================================")
        print("Cliente:", nombre_c)
        print("Total a pagar:", total_cliente)
        print("================================")


        total_ganancia += total_cliente



        mas_clientes = input("\n¿Hay más clientes? <si> <no>: ").lower()


        if mas_clientes == "no":
            break



print("\n================================")
print("Ganancia total del día:", total_ganancia)
print("================================")