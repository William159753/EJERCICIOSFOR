"""palabra = str(input("Ingrese una palabra: "))
numero = int(input("Ingrese un numero entero: "))
for i in range (numero):
    print (palabra)"""

"""edad = int(input("Ingrese su edad: "))
for i in range (1, edad+1):
    print (i)"""

numero = int(input("Ingrese un numero entero positivo: "))
if numero > 0:
    impares= []
    for i in range (1, numero +1,2):
        impares.append(str(i))
    print(impares)
else:
    print("Ingresar numeros enteros positivos.")

"""numero = int(input("Introduce un numero: "))
if numero > 0:
    factorial=1
    for i in range (1, numero+1):
        factorial *=i
    print(f"El factorial del numero {numero} es {factorial}")
else:
    print("Ingrsee un numero entero positivo")"""
