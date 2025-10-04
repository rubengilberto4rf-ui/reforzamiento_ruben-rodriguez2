"""
Crear diccionario para que tenga keys de numeros
"""
num_cubos = {}
# agregando 4 numeros al diccionario
for i in range(4):
    numero = int(input(f"Ingrese el numero entero {i+1}: "))
    num_cubos[numero] = numero ** 3

#Imprimiendo diccionario
print ("\nDiccionario con numero y sus respectivos cubos:", num_cubos)



