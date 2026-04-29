#Tabla del 10
#EACV
import pyfiglet
titulo = pyfiglet.figlet_format("Erick")
print(titulo)
numero = 10

#Bucle
#EACV
for i in range(1, 11):
    for j in range(1, 11):
        print(i, "x", j, "=" , i*j)