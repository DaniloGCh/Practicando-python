#Autor: Danilo Gonzalez Chavez

#region CADENA DE HOLA MUNDO
# # CADENA DE HOLA MUNDO
# #for i in range (1 , 10):
# #    print("hola mundo", i)
# #endregion

# #region PREGUNTAR POR EL NOMBRE Y QUE SALUDE
# #PRGUNTAR EL NOMBRE Y QUE TE SALUDE
# # print ("¿Cual es tu nombre usuario?")
# # print (" ")
# # nombre = input("intruduce tu nombre: ")
# # print ("hola mi estadimado ", nombre)
#endregion

#region HORAS TRABAJADAS
# #NUMERO DE HORAS TRABAJADAS, COSTO DE HORA TRABAJADA, TOTAL A PAGAR
# print("Hola, ¿cuantas horas haz trabajado?")
# print (" ")
# horas_t = int(input("introduce las horas trabajadas: "))
# valor_hora = int(input("introduce el valor de la hora: "))

# total_paga = horas_t*valor_hora

# print("tu paga correspondiente por las horas trabajadas es de :", total_paga) 
# endregion

# region PREGUNTA POR EDAD Y SI ERES MAYOR DE EDAD
# print ("Hola mi estimado, una pregunta ¿Cual es tu edad?")
# print ("")
# edad = int(input("ingrese su edad :"))
# mayoria_edad = 18 
# if edad >= mayoria_edad:
#    print("Eres mayor de edad ")
# else:
#    print("Eres menor de edad ")
#endregion

#region PEDIR CONTRASEÑA Y QUE COINCIDA CON LA ESTABLECIDA
# contraseña = 0
# contra_estable = 1234

# print("ingrese su contraseña par acceder")
# print (" ")
# contraseña = int(input("ingresa tu contraseña : "))

# if contraseña == contra_estable:
#    print("TU CONTRASEÑA COINCIDE CON LA CONTRASEÑA GUARDADA, ACCESO PERMITIDO")
# else:
#    print("TU CONTRASEÑA ES INCORRECTA, ACCSESO DENEGADO !!!")
#endregion

#region dividir dos numeros 
# #print("DEBES INTRODUCIR DOS NUMEROS PARA LA DIVISION")
# #print (" ")
# #n1 = int(input("ingresa el primer numero: "))
# #n2 = int(input("ingresa el segundo numero: "))

# #division = n1 / n2

# #print("el resultado de la division es", division) 
#endregion

#region NUMERO ENTERO Y VER SI ES PAR O IMPAR
# print("Debes ingresar un numero entero")
# print(" ")

# n1 = int(input("Ingresa el numero entero : "))


# if n1 % 2:
#    print ("El numero es impar")
# else: 
#    print("El numero es par")
#endregion

#region PRECIO POR RANGO DE EDADES

# print("RANGO DE EDADES Y PRECIOS, ELIGE LA OPCION")
# print("")
# print("1) 0 a 4 años = $0 ")
# print("2) 5 a 10 años = $500 ")
# print("3) 11 a 15 años = $550 ")
# print("4) 16 a 24 años = $1100 ")
# print("5) 25+ años = $5000 ")
# print(" ")

# opcion = int(input(" ingrese la opcion segun la edad de la persona: "))

# if (opcion == 1 or opcion == 2 or opcion == 3 or opcion == 4 or opcion == 5):

#    niño1 = 1 - 1
#    niño2 = 100+400
#    niño3 = 500+50
#    niño4 = 1000+100
#    niño5 = 4000+1000

#    if opcion == 1:
#        print("el niño entra gratis", niño1)
#    if opcion == 2:
#        print ("los niños de 5 a 10 años pagan", niño2 ,"pesos")
#    if opcion == 3:
#        print("los niños de 11 a 15 años pagan", niño3 ,"pesos")
#    if opcion == 4:
#        print("los niños de 16 a 24 años pagan", niño4 ,"pesos")
#    if opcion == 5:
#        print("los niños de 25 años y mas pagan", niño5 ,"pesos")
# else:
#    print("no existe este rango")
#endregion

#region CUENTA ATRAS HACIA EL LADO SEPARADO POR COMAS 

numero = int(input("ingrese un numero entero positivo: "))
while numero < 0:
   numero = int(input("ingrese un numero entero positivo: "))

for i in range(numero, -1, -1):
   if i == 0:
       print(i)
   else:
       print(i, end=",")
#endregion

#region REPETIR UNA PALABRA HASTA QUE SE ESCRIBA SALIR
#while True:
#    palabra = input("Ingrese una palabra: ")
#    if palabra == "salir":
#        break
#    print(palabra)
#endregion

#region PIRAMIDE DE ASTERISCOS
numero = int(input("Ingrese un número entero: "))
for i in range(1, numero+1):
   print("*" * i)
#endregion

#region piramide de numeros
# piramide de numeros
numero = int(input("Ingrese un número entero: "))

for i in range(numero):
    for j in range(i+1):
        print(numero, end="")
    print()
#endregion

