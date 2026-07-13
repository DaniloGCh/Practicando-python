#Autor: Danilo Gonzalez Chavez

from autoHerramientas import *

#Con esto puede llamar a cualquier funcion creada en prueba.py
from prueba3programacion import *

#lista de autos
lista_autos = obtenerAutos("AutosTEST2")

print("*************menu*************")
print("")

opciones_menu = [
    "Opcion 1) Buscar por Modelo o Marca",
    "Opcion 2) Buscar por llave y parametro",
    "Opcion 3) Emitir certificado",
    "Opcion 4) Bucar por patente",
    "Opcion 5) Buscar por año",
    "Opcion 6) Agregar propietario al automovil",
    "Opcion 7) Buscar por color favorito",

#agregar más opciones de forma similar
]
opciones_menu.append("Salir")

nombre_usuario = input("Nombre de Usuario: ")

fecha_actual = input("Fecha Actual: ")

color_favorito = input("Color favorito: ")


while (True):
    #Mostrar Menu
    for i, opcion in enumerate(opciones_menu):
        print(i+1,". ",opcion, sep="")
        
    #Seleccionar
    while (True):
        seleccion = input(">> :")
        if (validar_seleccion(seleccion,opciones_menu)):
            seleccion = int(seleccion)-1
            break
    if seleccion == int(seleccion):     
    #MOSTRAR OPCION --------------------
        print(opciones_menu[seleccion])

    #HACER ACCIONES ---------------------
    if (seleccion == 0): # opcion 1
        MarcaModelo (lista_autos,filtro)
        pausa ()

    if (seleccion == 1):#lista llaves opcion 2
        bus_llave_parametro (lista_autos,llave)
        pausa ()

    if (seleccion == 2):#certificado opcion 3
        # MOSTRAR LISTA DE AUTOS AL USUARIO
        mostrarautos (lista_autos)
        # SELECCIONAR OPCION DE AUTO
        opcion = int(input("Ingrese el número del automóvil a seleccionar: ")) - 1
        automovil_seleccionado = lista_autos[opcion]
        # MOSTRAR NOMBRE DE USUARIO Y FECHA
        print("")
        print("Nombre usuario: ",nombre_usuario)
        print("Fecha actual",fecha_actual)
        print("")
        # IMPIRIR CERTIFICADO
        certificado(automovil_seleccionado, nombre_usuario, fecha_actual)
        pausa ()

    if (seleccion == 3):#opcion 4
        buscar_patente (lista_autos,ingresa_patente)
        pausa ()

    if (seleccion == 4):#opcion 5
        buscar_x_año (lista_autos,buscar_año)
        pausa ()

    if (seleccion == 5):#opcion 6
        agregar_propietario(lista_autos,opcion,nombre_propietario)
        pausa ()
    
    if (seleccion == 6):#opcion 7
        mostrar_auto_colorFav (lista_autos,color_favorito)
        pausa ()

    if (seleccion == len(opciones_menu)-1):#opcionSALIR
        print("ADIOS")
        break
    