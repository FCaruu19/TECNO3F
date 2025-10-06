"""
#1
#Pedir nombre al usuario
nombre = input("ingrese su nombre: ")

#mostrar nombre mayus
print(nombre.upper())

#2
#pedir numero al ususario
suma = int(input("ingrese un numero para sumarle 5: "))

#mostrar numero del usuario + 5
print(suma + 5)


#3
#pedir nombre y apellido al usuario
nombre = input("ingrese su nombre: ")
apellido = input("ingrese su apellido: ")

#mostrar mensaje de bienvenida
print(f"Bienvenido al mundo {nombre.capitalize()} {apellido.capitalize()}, este es el lobby")


#4
# Pedir 5 números al usuario
n1 = float(input("Ingrese el primer número: "))
n2 = float(input("Ingrese el segundo número: "))
n3 = float(input("Ingrese el tercer número: "))
n4 = float(input("Ingrese el cuarto número: "))
n5 = float(input("Ingrese el quinto número: "))

# Calcular el promedio
promedio = (n1 + n2 + n3 + n4 + n5) / 5

# Mostrar el resultado
print(f"El promedio de los números es: {promedio}")
"""


#5
#pedir frase al usuario
frase = input("ingrese una frase motivacional: ")

#Mostrar frase mins
print(f"su frase es: {frase.lower()}")