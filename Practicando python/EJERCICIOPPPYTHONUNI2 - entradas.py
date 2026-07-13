#Autor: Danilo Gonzalez Chavez

personas = ["Niño", "Joven", "Adulto", "Adulto mayor", "Anular Pago", "SALIR"]
edades = ["6 a 12 años", "13 a 17 años", "18 a 59 años", "+60 años", "", ""]
precios = [9000, 15000, 35000, 5000, "", ""]
total_pago = 0
c_entradas = [0] * len(personas)

print(c_entradas)
print(" ")
print("******************CENTRO DE INVIERNO EL PARVIB******************")

while True:
    print(" ")
    print("ENTRADAS")
    print("----------------------------------------")

    # DESPLEGAR EL VALOR DE LAS ENTRADAS
    for i in range(len(personas)):
        print(i + 1, personas[i], edades[i], "$", precios[i])
    print("--------------------------------------------------")

    # SELECIONAR EL TIPO DE ENTRADA
    opc_entrada = int(input("SELECCIONA EL TIPO DE ENTRADA: "))
    opc_entrada -= 1
    print("LA ENTRADA SELECCIONADA ES | ", personas[opc_entrada], "$", precios[opc_entrada])
    
    if opc_entrada == 5:
        print("SALIR")
        break
    # ANULAR LA COMPRA
    if opc_entrada == 4:
        print("PAGO CANCELADO")
        break

    # PREGUNTAR LA CANTIDAD DE ENTRADAS QUE LLEVA
    c_entradas[opc_entrada] += int(input("CUANTAS ENTRADAS DESEA LLEVAR: "))
    print(c_entradas[opc_entrada], "ENTRADAS DE", personas[opc_entrada])

    # MOSTRAR EL PRECIO QUE LLEVA POR EL MOMENTO
    total_pago += precios[opc_entrada] * c_entradas[opc_entrada]
    print("EL PRECIO QUE LLEVAS POR EL MOMENTO ES | $", total_pago, ".")
    # PREGUNTAR SI QUIERE SEGUIR CON LA COMPRA
    continuar_con_compra = input("¿DESEA CONTINUAR CON LA COMPRA? (S/N)")

    # APLICAR DESCUENTO
    if opc_entrada == 0 and c_entradas[opc_entrada] >= 5:
        print("$", total_pago, "sin descuento")
        print("DESCUENTO 30 %")
        total_pago *= (1 - 0.30)
        print(total_pago)
    elif opc_entrada == 2 and c_entradas[opc_entrada] >= 6:
        print("$", total_pago, "sin descuento")
        print("DESCUENTO 40 %")
        total_pago *= (1 - 0.40)
        print(total_pago)
    elif opc_entrada == 3 and c_entradas[opc_entrada] >= 5:
        print("$", total_pago, "sin descuento")
        print("DESCUENTO 40 %")
        total_pago *= (1 - 0.40)
        print(total_pago)

    if continuar_con_compra.lower() == "n":
         # MOSTRAR VOUCHER
        print(" ")
        print("****************CENTRO DE INVIERNO EL PARVIN*********************")
        print("----------------------------------------------")
        personas.remove("Anular Pago")
        for i in range(len(personas) - 1):
            print(c_entradas[i], "ENTRADAS", personas[i])    
        print("----------------------------------------------")
        print("TOTAL A PAGAR : $", total_pago)
        break

   

