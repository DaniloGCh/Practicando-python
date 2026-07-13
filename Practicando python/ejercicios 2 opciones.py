#Autor: Danilo Gonzalez Chavez

menu = True
while menu == True:

        print("Menú de Opciones")
        print("[1] Obtener el largo de caracteres de una cadena de texto")
        print("[2] Buscar una letra dentro de una cadena de texto")

        opcion = int(input("Ingrese su opción:"))

        if opcion < 0 or opcion > 4:
            print("Opción ingresada no válida.\n")
        else:
            if opcion == 0:
                print("Muchas gracias por utlizar nuestros programas...")
                input("Presione cualquier tecla para continuar...\n")
                menu = False


            elif opcion == 1:
                frase = input("\nIngrese su frase:")
                print(f"La frase: {frase} , contiene {len(frase)} caracteres.\n")


            elif opcion == 2:
                frase = input("\nIngrerse su frase: ")
                fraseMinusculas = frase.lower()
                letra = input("Ingrese la letra que desea buscar: ")
                letraMinuscula = letra.lower()
                cantLetras = 0

                for i in range(len(frase)):
                    if fraseMinusculas[i] == letraMinuscula:
                        cantLetras += 1
                if cantLetras == 0:
                    print(f"La frase: '{frase}' no contiene la letra '{letra}'.\n")
                elif cantLetras == 1:
                    print(f"La frase: '{frase}' contiene {cantLetras} vez la letra '{letra}' buscada.\n")
                else: 
                    print(f"La frase: '{frase}' contiene {cantLetras} veces la letra '{letra}' buscada.\n")