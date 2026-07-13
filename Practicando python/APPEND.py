#Autor: Danilo Gonzalez Chavez

"""
Parte 1
Crear un programa que reciba "nombres" 
por parte del usuario
Y los guarde en una lista
Si recibe la palabra "salir", debe salir
"salir" no se guarda
"""

"""
Parte 2
El usuario quiere poder filtrar los nombres segun la letra inicial
Para eso, ingresa una letra y el programa imprime todos los nombres que comienzen con esa letra,
además los guarda en una nueva lista
"""

# RECIBIR NOMBRES
nombres = []  # Lista para almacenar los nombres

while True:
    nombre = input("Ingresa un nombre (o escribe 'salir' para terminar): ")
    
    if nombre.lower() == "salir":
        break  # Terminar el bucle si el usuario escribe 'salir'
    else:
        nombres.append(nombre)  # Agregar el nombre a la lista
    
print("Los nombres ingresados son:")
for nombre in nombres:
    print("-", nombre)

# FILTRAR NOMBRES POR LETRA
nombres_filtrados = []  # Lista para almacenar los nombres filtrados
while True:
    letra_filtro = input("Ingresa una letra para filtrar los nombres (o escribe 'salir' para terminar): ")
    
    # El método startswith() en Python se utiliza para verificar si una 
    #     # cadena de texto comienza con un determinado prefijo. Toma como 
    #     # argumento el prefijo que se desea buscar y devuelve True si la 
    #     # cadena comienza con ese prefijo, y False en caso contrario.
    #     # cadena.startswith(prefijo)

    if letra_filtro.lower() != "salir": #"!= significa no es igual "
        for nombre in nombres:
            if nombre.lower().startswith(letra_filtro.lower()) and nombre not in nombres_filtrados: #nombre not in nombres_filtrados: esto verifica que el dato que se esta agregando, no se encuentre ya en la lista para no repetir datos
                nombres_filtrados.append(nombre)
        
        if nombres_filtrados: #Esta linea sirve para ver si la lista nombres_filtrados no esta vacia. Si la lista contiene al menos un elemento, esta condicion sera True
            print("Los nombres que comienzan con la letra", letra_filtro, "son:")
            for nombre in nombres_filtrados:
                print("-", nombre)
        else:
            print("No hay nombres que comiencen con la letra", letra_filtro)

        filtrar_mas = input("quieres volver a filtrar: si(s) no(n) :")
        if filtrar_mas.lower() == "s":
            print("nombres guardados en lista nombres_filtrados: ", nombres_filtrados)
        elif filtrar_mas.lower()== "n":
            print("Se sale del sistema, Adios")
            break
        else:
            print("opcion no valida vuelva a reponder si(s) o no(n)")
            filtrar_mas = input("quieres volver a filtrar: si(s) no(n) :")
            if filtrar_mas.lower() == "s":
                print("nombres guardados en lista nombres_filtrados: ", nombres_filtrados)
            elif filtrar_mas.lower()== "n":
                print("Se sale del sistema, Adios")
                break
            else:
                print("opcion no valida vuelva a reponder si(s) o no(n)")
                filtrar_mas = input("quieres volver a filtrar: si(s) no(n) :")
                if filtrar_mas.lower() == "s":
                    print("nombres guardados en lista nombres_filtrados: ", nombres_filtrados)
                elif filtrar_mas.lower()== "n":
                    print("Se sale del sistema, Adios")
                    break
                else:
                    print("ingreso una respuesta no valida muchas veces, el sistema se cierra. Adios")
                    break
    else:
        break        
            


