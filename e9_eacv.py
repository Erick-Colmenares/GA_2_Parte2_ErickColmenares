#Cuenta Regresiva
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")
print(titulo)
numero = int(input("Ingrese un numero: "))
#Bucle
#EACV
for i in range(numero, -1, -1):
    print(i, end= ",")