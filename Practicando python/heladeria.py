#Autor: Danilo Gonzalez Chavez

print ("BIENVENIDO A LA HELADERIA SUPERBOOM")
print (" ")
o_helado = 1
sabor = 0
c_helados = 0
cont_sabores = 0
c_agregado = 0
vainilla = 500
chocolate = 600
chocomenta = 600
frambuesa = 550
s_chocolate = 500
s_manjar = 400
s_frambuesa = 500
s_manzana = 600
print ("ELIJA EL SABOR DE SU HELADO ")
while o_helado == 1:
    c_helados = c_helados+1
    while True:
        print ("1) vainilla $500 2)chocolate $600 3)chocomenta $600 4)frambuesa $550 5)no quiero mas sabores")
        sabor = int(input("ingrese su opcion :"))
        if sabor == 1:
            cont_sabores = cont_sabores+vainilla
            print("sabor vainilla 500 pesos")
            print ("")
        elif sabor == 2:
            cont_sabores =cont_sabores+chocolate
            print ("sabor chocolate 600 pesos")
            print("")
        elif sabor == 3:
            cont_sabores =cont_sabores+chocomenta
            print("sabor chocomenta 600 pesos")
            print(" ")
        elif sabor == 4:
            cont_sabores =cont_sabores+frambuesa
            print("sabor frambuesa 550 pesos")
            print (" ")
        else:
            print("no se agregan mas sabores")
            break 
    print(" ")
    print("fin de los sabores")
    #print("Total sin agregados" ,cont_sabores , "pesos")
    print(" ")
    print("Desea algun agregado 1)si 2)no")
    print (" ")
    agregado = int(input("ingrese su opcion :"))
    if agregado == 1:
        print("elija el sabor de sus agregados")
        print (" ")
        while True:
            print ("1) salsa de chocolate $500, 2)salsa de manjar $400 3)salsa de frambuesa $500 4)salsa de manzana $600 5)No quiero mas agregados")
            s_agregado = int(input("agrege la opcion de su agergado :"))
            print(" ")
            if s_agregado == 1:
                c_agregado = c_agregado+ s_chocolate
                print("salsa de chocolate 500 pesos")
                print(" ")
            elif s_agregado == 2:
                c_agregado =c_agregado+ s_manjar
                print ("salsa de manjar 400 pesos")
                print(" ")
            elif s_agregado == 3:
                c_agregado =c_agregado+ s_frambuesa
                print("salsa de frambuesa 500 pesos")
                print(" ")
            elif s_agregado == 4:
                c_agregado =c_agregado+ s_manzana
                print("salsa de manzana 600 pesos")
                print (" ")
            elif s_agregado == 5:
                print("no se agregan mas salsas")
                break
            print (" ")
    else:
        print("no se agregan salsas")
    print (" ")
    print("fin de los agregados")
    #print("total de los agregados" , c_agregado , "pesos")
    print(" ")
    #print ("total de la compra" , cont_sabores+c_agregado, "pesos" )
    print (" ")
    print ("desea otro helado 1)si 2) no")
    o_helado = int(input("ingrese su opcion : "))

print (" ")
print("cantidad de helados : ",c_helados )
print("Total de la compra" , cont_sabores+c_agregado, "pesos" )