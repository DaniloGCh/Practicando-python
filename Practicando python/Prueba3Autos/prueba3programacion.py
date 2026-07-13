#Autor: Danilo Gonzalez Chavez

#------NO CAMBIAR ---------
from autoHerramientas import *
#---------------------------
#puede cargar cualquier archivo cambiando este parametro
nombre_archivo = "AutosTEST2"

#puede cambiar la forma de la lista entre:
#lista de diccionario -> tipo_lista = "diccionario"
#lista de listas -> tipo_lista = "lista"
tipo_lista = "diccionario"

lista_autos = obtenerAutos(nombre_archivo,tipo_lista)

#------------
# for llaves in lista_autos:
#     print(llaves.keys())
buscar_propietario = 0
nombre_propietario = 0
buscar_color = 0
opcion = 0
filtro = 0
llave = 0
parametro = 0
ingresa_patente = 0
buscar_año = 0

#MOSTRAR LISTA DE AUTOS
def mostrarautos (lista_autos):
    for n, autoslista in enumerate(lista_autos):
        print(n+1,"|",autoslista["marca"],"|",autoslista["modelo"],"|",autoslista["año"],"|",autoslista["patente"],"|",autoslista["color"])

#BUSCAR POR MARCA/MODELO
def MarcaModelo (lista_autos:list,filtro:str):
    filtro = input("ingrese marca o modelo que desea buscar: ")
    for num,nom_marca_mode in enumerate(lista_autos):
        lista_filtro = []
        if filtro.lower() in nom_marca_mode["marca"].lower():
            lista_filtro.append(filtro)
            print("")
            print("----------------Marca Encontrada------------------")
            print("")
            print(num+1,nom_marca_mode["marca"],nom_marca_mode["modelo"],nom_marca_mode["año"],nom_marca_mode["patente"],nom_marca_mode["color"])
        if filtro.lower() in nom_marca_mode["modelo"].lower():
            lista_filtro.append(filtro)
            print("")
            print("----------------Modelo Encontrado------------------")
            print("")
            print(num+1,nom_marca_mode["modelo"],nom_marca_mode["marca"],nom_marca_mode["año"],nom_marca_mode["patente"],nom_marca_mode["color"])
    else:
        print("")
        print("No hay mas marcas o modelos encontrados")
#IMPRIMIR CERTIFICADO:
def certificado(lista_autos:list, nombre_usuario:str, fecha_actual:str):

    print(nombre_usuario, "Emite certificado que :")
    print("El vehículo",lista_autos["marca"], lista_autos["modelo"], "con patente: ",lista_autos["patente"])
    print("De color",lista_autos["color"])
    print("Queda registrado oficialmente a la fecha de: ",fecha_actual)
    
#BUSCAR POR PATENTE----------------------
def buscar_patente (lista_autos:list,ingresa_patente:str):
    ingresa_patente = input("ingresa la patente: ")        
    for p,patente in enumerate(lista_autos):
        paten= []
        if ingresa_patente == patente["patente"]:
            paten.append(ingresa_patente)
            print("")
            print("--------------PATENTE ENCONTRADA---------------")
            print("")
            print(p+1,patente["patente"],patente["marca"],patente["modelo"],patente["año"],patente["color"])

#BUSCAR POR AÑO
def buscar_x_año (lista_autos:list,buscar_año:int):      
    buscar_año = int(input("ingresa dos numeros para buscar el año:  ")) 
    for a,anio_auto in enumerate(lista_autos):
        anio = []
        if str(buscar_año) in str(anio_auto["año"]):
            anio.append(buscar_año)
            print("")
            print("--------------AÑO ENCONTRADO---------------")
            print("")
            print(a+1,anio_auto["año"],anio_auto["marca"],anio_auto["modelo"],anio_auto["patente"],anio_auto["color"])

#AGREGAR PROPIETARIO
def agregar_propietario (lista_autos:list,opcion:str,nombre_propietario):
    mostrarautos(lista_autos)
    opcion = int(input("Ingrese el número del automóvil a seleccionar: ")) - 1
    print("haz seleccionado", lista_autos[opcion])
    nombre_propietario = input("ingresa tu nombre: ")
    lista_autos[opcion]["nombre_propietario"] = nombre_propietario
    print("Eres propietario de", lista_autos[opcion])
    pausa()
    print("---------------------------------------------------------")
    print("LISTA DE VEHICULOS ACTUALIZADA")
    print("---------------------------------------------------------")
    for num, lis_actualizada in enumerate(lista_autos):
        print(num+1,lis_actualizada)

#BUSCAR POR MARCA
def Marca (lista_autos:list,filtro:str):
    filtro = input("ingrese marca que desea buscar: ")
    for num,nom_marca in enumerate(lista_autos):
        lista_filtro = []
        if filtro.lower() in nom_marca["marca"].lower():
            lista_filtro.append(filtro)
            print("")
            print("----------------Marca Encontrada------------------")
            print("")
            print(num+1,nom_marca["marca"],nom_marca["modelo"],nom_marca["año"],nom_marca["patente"],nom_marca["color"])

#BUSCAR POR MODELO
def modelo (lista_autos:list,filtro:str):
    filtro = input("ingrese modelo que desea buscar: ")
    for num,nom_mode in enumerate(lista_autos):
        lista_filtro = []
        if filtro.lower() in nom_mode["modelo"].lower():
            lista_filtro.append(filtro)
            print("")
            print("----------------Modelo Encontrado------------------")
            print("")
            print(num+1,nom_mode["modelo"],nom_mode["marca"],nom_mode["año"],nom_mode["patente"],nom_mode["color"])

#BUSCAR POR COLOR
def buscar_x_color (lista_autos:list,buscar_color:str):
    buscar_color = input("Ingresa el color a buscar :")
    for c,bus_color in enumerate(lista_autos):
        color = []
        if buscar_color.lower() in bus_color["color"].lower():
            color.append(buscar_color)
            print("")
            print("--------------COLOR ENCONTRADO---------------")
            print("")
            print(c+1,bus_color["color"],bus_color["marca"],bus_color["modelo"],bus_color["año"],bus_color["patente"])

#BUSCAR POR LLAVE Y PARAMETRO
def bus_llave_parametro (lista_autos:list, llave:str):
    print("Ingrese llave de busqueda:\nMarca / Modelo / Año / Patente / Color")
    llave = input(">> ")
    if llave.lower() == "marca":
        Marca (lista_autos,filtro)
    if llave.lower() == "modelo":
        modelo (lista_autos,filtro)
    if llave.lower() == "patente":
        buscar_patente (lista_autos,ingresa_patente)
    if llave.lower() == "año":
        buscar_x_año (lista_autos,buscar_año)
    if llave.lower() == "color":
        buscar_x_color(lista_autos,buscar_color)

#BUSCAR POR COLOR FAVORITO
def mostrar_auto_colorFav (lista_autos:list, color_favorito:str):
    for num, color_auto in enumerate(lista_autos):
        auto_color_favorito = []
        if color_favorito.lower() in color_auto["color"].lower():
            auto_color_favorito.append(color_auto)
            print("")
            print("Los automóviles de color",color_favorito,"son :")
            print("")
            print(num+1,"Marca:", color_auto['marca'],"Modelo:",color_auto['modelo'],"Color:", color_auto['color'])

