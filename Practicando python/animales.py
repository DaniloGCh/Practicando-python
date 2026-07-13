#Autor: Danilo Gonzalez Chavez

dias = ["Lunes","Martes","Miercoles","Jueves","Viernes","Sabado","Domingo"]

prod_nombre = ["CatChow","DogChow","CasuarioChow"]
prod_precio = [2500,2500,4000]
prod_stock = [4,3,4]

total_ganancia = 0

indice_dia = int(input("Ingrese un número del 0 al 6 para seleccionar el día de la semana: "))

if 0 <= indice_dia < len(dias):

    que_dia_es_hoy = dias[indice_dia]

    print(f"Hoy es {que_dia_es_hoy}.")

    while True:

        nombre = input("Ingrese su nombre: ")
        tipo = input("Ingrese su tipo de mascota: ")

        total_compra = 0

        while True:

            print("\nProductos disponibles:")

            for i in range(len(prod_nombre)):
                print(i+1," | ",prod_nombre[i]," $",prod_precio[i]," | Stock:",prod_stock[i],sep="")

            op = int(input("Ingrese su opcion: "))
            op -= 1

            if op < 0 or op >= len(prod_nombre):
                print("Opción inválida.")
                continue

            if prod_stock[op] <= 0:
                print("Producto agotado.")
                continue

            cant = int(input("Ingrese la cantidad deseada: "))

            if cant <= 0:
                print("La cantidad debe ser mayor que cero.")
                continue

            if cant > prod_stock[op]:
                print("Se ha sobrepasado la cantidad de productos disponibles.")
                continue

            prod_stock[op] -= cant

            total_compra += prod_precio[op] * cant

            print("Su total es: $", total_compra, sep="")

            if que_dia_es_hoy == "Lunes":

                if tipo.lower() in ["gato","perro","erizo","ornitorrinco"]:

                    print("Tiene descuento de 20%")
                    print("Descuento: $", total_compra * 0.20)

                    descuento = 0.20
                    total_compra *= (1-descuento)

                if tipo.lower() in ["casuario","gaviota"]:

                    print("Tiene descuento de 40%")
                    print("Descuento: $", total_compra * 0.40)

                    descuento = 0.40
                    total_compra *= (1-descuento)

            if que_dia_es_hoy == "Miercoles":

                if total_compra > 15000:

                    print("Tiene un descuento del 15%")
                    print("Descuento: $", total_compra * 0.15)

                    descuento = 0.15
                    total_compra *= (1-descuento)

            print("Su nuevo total es: $", round(total_compra), sep="")

            salida = input("¿Quiere seguir comprando? <si> <no>: ")

            if salida.lower() == "no":
                break

        total_ganancia += total_compra

        salida = input("¿Hay más clientes? <si> <no>: ")

        if salida.lower() == "no":
            break

else:
    print("El número ingresado no corresponde a un día de la semana.")

print("\nLas ganancias son: $", round(total_ganancia), sep="")
print("Bye bye")