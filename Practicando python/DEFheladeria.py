#Autor: Danilo Gonzalez Chavez

"""Una heladería necesita un programa que ayude a calcular el precio de sus porciones de
helado. Para esto el costo depende del sabor y la cantidad de bolitas.
"""

sabor = ["Vainilla", "Chocolate", "ChocoMenta", "Frambuesa"]
precio_bolita = [500, 600, 600, 550]

agregados = [
    "Salsa de Chocolate",
    "Salsa de Manjar",
    "Salsa de Frambuesa",
    "Salsa de Manzana"
]

p_agregados = [500, 400, 500, 600]

contador_helados = 0
total_general = 0

while True:

    contador_helados += 1
    total = 0          # Total del helado actual
    total_agregados = 0

    # ---------------- SABORES ----------------

    while True:

        print("\n******** SABORES ********")

        for s in range(len(sabor)):
            print(s + 1, ". |Sabor:", sabor[s],
                  "|Precio por bolita $", precio_bolita[s])

        opc_sabor = int(input("¿Qué sabor deseas?: ")) - 1

        if opc_sabor < 0 or opc_sabor >= len(sabor):
            print("Opción inválida.")
            continue

        print("EL SABOR SELECCIONADO ES:", sabor[opc_sabor])

        bolitas = int(input("¿Cuántas bolitas quieres?: "))

        print("Bolitas de", sabor[opc_sabor], ":", bolitas)

        total += precio_bolita[opc_sabor] * bolitas

        print("Subtotal del helado: $", total)

        agregarotrosabor = input(
            "¿Quieres agregar otro sabor a tu helado? (s/n): ")

        if agregarotrosabor.lower() == "s":
            print("Elige el otro sabor.")
            print("Llevas un subtotal de: $", total)
        else:
            print("No se agrega otro sabor.")
            break

    # ---------------- AGREGADOS ----------------

    while True:

        print("\n******** AGREGADOS ********")

        for a in range(len(agregados)):
            print(a + 1, ". |", agregados[a],
                  "|Precio $", p_agregados[a])

        opc_agregado = int(input("¿Qué agregado deseas?: ")) - 1

        if opc_agregado < 0 or opc_agregado >= len(agregados):
            print("Opción inválida.")
            continue

        print("AGREGADO SELECCIONADO:", agregados[opc_agregado])

        total_agregados += p_agregados[opc_agregado]

        print("Total agregados: $", total_agregados)
        print("Total del helado: $", total + total_agregados)

        otro_agregado = input("¿Desea otro agregado? (s/n): ")

        if otro_agregado.lower() == "s":
            print("Seleccione el siguiente agregado.")
        else:
            print("No hay más agregados.")
            break

    # ----------- TOTAL DEL HELADO -------------

    total_helado = total + total_agregados
    total_general += total_helado

    print("\n===================================")
    print("Helado Nº", contador_helados)
    print("Total sabores: $", total)
    print("Total agregados: $", total_agregados)
    print("TOTAL HELADO: $", total_helado)
    print("===================================")

    # ----------- OTRO HELADO -------------

    agregarotrohelado = input(
        "¿Desea agregar otro helado? (s/n): ")

    if agregarotrohelado.lower() == "s":
        print("\nSelecciona el siguiente helado.\n")
    else:
        print("\nNo se agrega otro helado.")
        break

# ------------ RESUMEN FINAL ------------

print("\n===================================")
print("RESUMEN DE LA COMPRA")
print("===================================")
print("Helados pedidos:", contador_helados)
print("TOTAL A PAGAR: $", total_general)
print("Gracias por su compra.")

