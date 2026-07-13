#Autor: Danilo Gonzalez Chavez

mill = 1_000_000

ente = input("ingrese el ente (empresa/persona) : ")
ingreso_mensual = int(input("ingrese el pago mensual : "))

if ingreso_mensual <= 1.5*mill:
    if ente == "empresa":
        print ("Tu impuesto es de 7%" , ingreso_mensual*0.07)
    if ente == "persona":
        print ("tu impuesto es de 5%" , ingreso_mensual*0.05)
if ingreso_mensual >= 1.5*mill and ingreso_mensual < 4*mill:
    if ente == "empresa":
        print ("Tu impuesto es de 10%" , ingreso_mensual*0.10)
    if ente == "persona":
        print ("tu impuesto es de 8%" , ingreso_mensual*0.08)
if ingreso_mensual >= 4*mill and ingreso_mensual < 7*mill:
    if ente == "empresa":
        print ("Tu impuesto es de 12%" , ingreso_mensual*0.12)
    if ente == "persona":
        print ("tu impuesto es de 10%" , ingreso_mensual*0.10)
if ingreso_mensual >= 7*mill and ingreso_mensual < 12*mill:
    if ente == "empresa":
        print ("Tu impuesto es de 16%" , ingreso_mensual*0.16)
    if ente == "persona":
        print ("tu impuesto es de 12%" , ingreso_mensual*0.12)
if ingreso_mensual > 12*mill:
    if ente == "empresa":
        print ("Tu impuesto es de 20%" , ingreso_mensual*0.20)
    if ente == "persona":
        print ("tu impuesto es de 15%" , ingreso_mensual*0.15)

