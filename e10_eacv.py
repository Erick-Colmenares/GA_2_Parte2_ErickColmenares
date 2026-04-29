#Inversion
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")
print(titulo)
cuenta = float(input("Ingrese la Cantidad de dinero a Invertir: "))
interes = float(input("Ingrese el Interes Anual: "))
anio = int(input("Ingrese los anios que dura la Inversion: "))

#Bucle
#EACV
for i in range(anio):
    cuenta *= 1 + interes / 100
    print("El Capital en ", str(i + 1), " años", str(round(cuenta, 2)))