#Triangulo
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")
print(titulo)
numero = int(input("Ingrese la altura del triangulo: "))

#Bucle
#EACV
for i in range(numero):
    for j in range(i + 1):
        print("*", end= "")
    print(" ")