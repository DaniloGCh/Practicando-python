#Autor: Danilo Gonzalez Chavez

# DICCIONARIO

# pepito = {
#     "nombre":"Pepito",
#     "edad":4,
#     "peso":20,
#     "armas":6,
#     "tipo":"Gato",
#     "HP":1000,
#     "genero":"no binario"
# }

# """
# Ej:
# Imprimir datos de pepito de la siguiente forma

# <nombre> <edad> <HP> <genero>

# el print debe verse asi: print(pepito[llave],end=" ")
# """

# lista_llaves = ["nombre","edad","HP","genero"]
# for llave in lista_llaves:
#     print(pepito[llave],"/",sep="",end= ".")



metralleta = {
    "nombre":"Metralleta",
    "tipo":"Gato",
    "edad":2
}

guarencin = {
    "nombre":"Guarencin III de Cataluña",
    "tipo":"pajaro",
    "color":"azul",
    "edad":19 
}

juan = {
    "tipo":"Caballo",
    "nombre":"Juan",
    "debilidad":"Fuego",
    "edad":7
}

charqui = {
    "edad": 10,
    "tipo":"Cuy",
    "nombre":"Charquican"
}

lista_mascotas = [metralleta,guarencin,juan,charqui]

for mascota in lista_mascotas:
    print(mascota["edad"]) #si no existe la llave el programa falla




