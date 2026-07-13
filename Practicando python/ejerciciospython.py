#Autor: Danilo Gonzalez Chavez

# region CONTRASENA E INTENTOS
# cont = 0
# cont_est = 1234
# intentos = 3
# acceso = False 

# while (intentos > 0) and (acceso == False) :
#     cont = int (input("ingrese contraseña: "))
#     if (cont == cont_est):
#         print("ACCESO PERMITIDO")
#         acceso = True 
#     else:
#         intentos = intentos-1 
#         print ("ERROR EN LA CONTRASEÑA")
#         print ("Quedan", intentos, "intentos disponibles")

# if (acceso == True):
#     print ("BIENVENIDO")
# else:
#     print("BLOQUEADO")
#endregion

#region CALCULADORA SIMPLE
# num1 = float (input("ingrese el primer numero:"))
# num2 = float (input("ingrese el segundo numero:"))

# suma = num1 + num2
# resta = num1 - num2 
# multiplicacion = num1 * num2
# division = num1 / num2
# porcentaje = num1*num2/100


# print ("valor de la suma es" ,suma)
# print ("valor de la resta es" ,resta)
# print ("valor de la multiplicacion es" ,multiplicacion)
# print ("valor de la division es" ,division)
# print ("valor del porcentaje es" ,porcentaje)

# endregion

# region COSTO DE ARTICULO
# # # Costo de un articulo vendido
# art_1 = float(input("ingrese valor de articulo:"))
# cant_dinero = float(input("dinero entregado:"))


# cambio = cant_dinero - art_1
# faltante = art_1 - cant_dinero

# if (cambio <0):
#     print ("falta dinero en el pago, dinero faltante:",faltante)

# elif (cambio == 0):
#     print ("se ha pagado exacto")

# if (cambio >0 ):
#     print ("el cambio a dar es:",cambio)
# endregion

# region AREA DE UN CIRCULO
# # # el area de un ciculo se calcula como : pi * radio elevado a 2
# # # la longitud de un ciculo = 2 * pi * radio 
# # # libreria = import math para obtener valor de pi

# import math 

# radio = float(input("ingrese el radio del ciculo: "))

# area= math.pi*pow(radio,2)
# longitud = 2 * math.pi * radio

# print ("el area del circulo es", area)
# print ("la longitud del circulo es", longitud)
# endregion

# region EL DOBLE DE UN NUMERO
# # #El doble de un numero !!!

# num1 = int(input("numero a doblar :"))

# multi = num1 * 2 

# print ("el doble del numero es :", multi) 
# endregion

# region NUMERO POSITIVO NEGATIVO
# # # Numero positivo o negativo

# num = float(input("ingrese numero :"))

# if num >= -1:
#     print ("El numero es positivo")

# else:
#     print ("El numero es negativo") 
# endregion

# region NUMERO MAYOR Y POR CUANTO ES MAYOR
# # # numero mayor y por cuanto es mayor

# num1 = int(input("ingrese el primer numero :"))
# num2 = int(input("ingrese el segundo numero :"))


# if (num1 > num2):
#      print ("el numero", (num1), "es mayor que",(num2))  
#      print ("es mayor por", num1-num2)  

# else:
#     print("el numero", (num2), "es mayor que", (num1))
#     print ("es mayor por", num2-num1)
# endregion

# region NUMEROS PAR E IMPAR
# # # numeros impares

# num1 = int(input("ingrese numero uno :"))
# num2 = int(input("ingrese numero dos :"))
# num3 = int(input("ingrese numero tres :"))

# if num1 % 2 == 0:
#     print ( num1,"es par.")
# else:
#     print ( num1,"es impar.")

# if num2 % 2 == 0:
#     print ( num2,"es par.")
# else:
#     print ( num2,"es impar.")

# if num3 % 2 == 0:
#     print ( num3,"es par.")
# else:
#     print ( num3,"es impar.")
# endregion

# region MULTIPLICACION MAYOR O MENOS QUE LA SUMA 
# # # MULTIPLICACION MAYOR O MENOR QUE LA SUMA

# num1 = int(input("ingrese numero uno :"))
# num2 = int(input("ingrese numero dos :"))
# num3 = int(input("ingrese numero tres :"))

# multi = num1 * num2
# suma = num1 + num2 + num3

# if (multi > suma):
#      print ("la multiplicacion", (multi), "es mayor que la suma",(suma))   

# else:
#     print("la suma", (suma), "es mayor que la multiplicaion", (multi))
# endregion

# region CALCULADORA CON WHILE
# # CALCULADORA con while
# n1 = float(input("Introduce tu primer numero: ") )
# n2 = float(input("Introduce tu segundo numero: ") )

# opcion = 0
# while True:
#     print("""
#     Dime, ¿que operacion quieres hacer?
    
#     1) Sumar los dos numeros
#     2) Restar los dos numeros
#     3) Multiplicar los dos numeros
#     4) Dividir los dos numeros
#     5) Cambiar los numeros elegidos
#     6) Apagar calculadora
#     """)
#     opcion = int(input("Elige una opcion: ") )     

#     if opcion == 1:
        
#         print("RESULTADO: La suma de",n1,"+",n2,"es igual a",n1+n2)
#     elif opcion == 2:
        
#         print("RESULTADO: La resta de",n1,"-",n2,"es igual a",n1-n2)
#     elif opcion == 3:
        
#         print("RESULTADO: La multiplicacion de",n1,"*",n2,"es igual a",n1*n2)
#     elif opcion == 4:
        
#         print("RESULTADO: La division de",n1,"/",n2,"es igual a",n1/n2)
#     elif opcion == 5:
        
#         n1 = float(input("Introduce tu primer número: ") )
#         n2 = float(input("Introduce tu segundo número: ") )
#     elif opcion == 6:
#         break
#     else:
#         print("Opción incorrecta")
# endregion

# region DOLAR A PESOS DEPENDIENDO DEL PAIS
# # 1 dolas es = a 820.60 pesos chilenos

# PAdolar_chile = float(input("ingrese el precio actual del dolar:"))
# dolares = float(input("ingrese la cantidad de dolares a convertir:"))

# cpeso = dolares * PAdolar_chile

# print("los dolares que ingreso equivalen a", cpeso,"pesos")
# endregion

# region CALCULADORA CON IF / ELSE
# # # agregar print para dar las opcciones

# print("INGRESE LA OPCION")
# print(" ")
# print("1) suma")
# print("2) resta")
# print("3) multi")
# print("4) division")
# print(" ")
# print("INGRESE LA OPCION")

# opcion = int(input("que operacion quieres realizar :"))

# if (opcion == 1 or opcion == 2 or opcion == 3 or opcion == 4):

#     n1 = int(input("ingrese primer numero :"))
#     n2 = int(input("ingrese segundo numero :"))

#     suma = n1+n2
#     resta = n1-n2
#     multi = n1*n2
#     division = n1/n2

#     if opcion == 1:
#         print("suma : ", suma)
#     if opcion == 2:
#         print("resta : ", resta)
#     if opcion == 3:
#         print("multiplicacion : ", multi)
#     if opcion == 4:
#         print("division : ", division)
# else:
#     print("ERROR")
# endregion

#region obeja
# Pedir al usuario el tamaño del grupo a contar
tamanio_grupo = int(input("Ingrese el tamaño del grupo a contar: "))

# Inicializar contadores
cant_blancas = 0
cant_negras = 0
total = 0

# Pedir al usuario el color de cada oveja de forma manual
while True:
    color = input("Ingrese el color de la oveja (BLANCA o NEGRA), o 'FIN' para terminar: ")

    # Si se ingresa 'FIN', salir del bucle
    if color == "FIN":
        break

    # Contar oveja del color correspondiente
    if color == "BLANCA":
        cant_blancas += 1
    elif color == "NEGRA":
        cant_negras += 1
    else:
        print("Color inválido. Ingrese solo BLANCA o NEGRA.")
        continue

    # Actualizar el total de ovejas
    total = cant_blancas + cant_negras

    print("El total de ovejas es:", total)

    # Si se llega al tamaño del grupo, verificar si se detiene la cuenta
    if total % tamanio_grupo == 0:
        if cant_blancas > cant_negras:
            break

# Calcular porcentajes
if total > 0:
    porcentaje_blancas = cant_blancas / total * 100
    porcentaje_negras = cant_negras / total * 100

    # Mostrar resultados
    print("\nRESULTADOS")
    print("Total de ovejas:", total)
    print("Cantidad de ovejas blancas:", cant_blancas)
    print("Cantidad de ovejas negras:", cant_negras)
    print("Porcentaje de ovejas blancas:", round(porcentaje_blancas, 2), "%")
    print("Porcentaje de ovejas negras:", round(porcentaje_negras, 2), "%")
else:
    print("No se ingresaron ovejas.")
#endregion

#region
def calcular_precio(edad):
    if edad < 5:
        return 0
    elif edad < 11:
        return 500
    elif edad < 16:
        return 500 + 50*(edad-8)
    elif edad < 26:
        return 1000 + 100*(edad-10)
    else:
        return 5000

num_clientes = int(input("Ingrese el número de clientes: "))
total = 0

for i in range(num_clientes):
    edad = int(input("Ingrese la edad del cliente {}: ".format(i+1)))
    precio = calcular_precio(edad)
    print("El precio de la entrada para el cliente {} es de ${}".format(i+1, precio))
    total += precio

print("El precio total de las entradas es de ${}".format(total))

#endregion

