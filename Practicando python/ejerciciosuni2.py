#Autor: Danilo Gonzalez Chavez

#region BORRAR TERMINAL Y LOWER
## Responder con una variable definida
# import os 
# borrar = os.system("cls")

# palabra = input("ingresa la palabra : ")
# if palabra.lower() == "hola":
#     print ("Que tal")
# else:
#     print("Adios")


## Texto convertido en minuscula
# texto = "HOLA QUE TAL"
# input("ingresa un texto : ")
# if texto.lower() == "hola que tal":
#     print("escrito corretamente")
# else :
#     print("error")


## Pedir nombre
# nombre = "DANILO"
# input ("ingresa el nombre: ")
# if nombre.lower() == "danilo":
#     print("Hola ", nombre, "adios")
# else:
#     print("error")
#endregion

#region IMPORT TIME 
# import time

# num = int(input("ingresa el numero: "))
# time.sleep(num)
# print("Adios, me voy luego de", num, "segundos")

# from time import gmtime, strftime
#endregion

#region REPETIR Y CONDICION DE SALIR
# palabra = input(" ingresa la palabra :")
# for i in range (10):
#     print(palabra)


# while (True):
#     palabra = input("ingresa la palabra : ")
#     if palabra == "salir":
#         print("adios")
#         break
#endregion

#region ##SUMAR LOS DIGITOS DE UN NUMERO

# num = int(input("ingrese el numero : "))
# suma = 0
# str_num = str(num)
# for digito in str_num:
#     suma += int(digito)
# print("la suma de los digitos de", num ,"es", suma)
#endregion

#region VALOR_ASCII
# letra = input("ingrese solo una letra: ")
# valor_ascii = ord(letra)

# print("el valor ascii de",letra, "es", valor_ascii)


# import os
# os.system("cls")

# letra1 = input("ingresa la p.letra: ")
# letra2 = input("ingresa la s.letra: ")

# if letra1 > letra2:
#     print(letra1, "es mayor")
# elif letra2 > letra1:
#     print(letra2, "es mayor")
# else:
#     print("tiene el mismo valor")

# import time
# time.sleep(3)

# valor_ascii = ord(letra1)
# valor_ascii1 = ord(letra2)

# print ("el valor ascii de", letra1, " es" , valor_ascii)
# print ("el valor ascii de" , letra2, "es", valor_ascii1)
#endregion

#region## BARRA DE CARGA

# valor = int(input("ingrese el valor : "))
# largo = 20 
# porcentaje = int(valor/ 100 * largo)
# barra = "*" * porcentaje + "-" * (largo - porcentaje)
# print (barra + "/ (" + str(valor) + "%)")
#endregion
