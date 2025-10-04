"""
Programa para saber si la palabra está dentro de una oracion
"""
# Ingreso de frase
frase = input("Ingrese una frase de varias palabras: ")
palabra = input("Ingrese la palabra a buscar: ")

# Convertir ambos a minúsculas para ignorar mayúsculas/minúsculas
frase_lower = frase.lower()
palabra_lower = palabra.lower()

# Buscar la palabra en la frase
posicion = frase_lower.find(palabra_lower)

# Imprimir resultados si se encuentra la palabra en frase
if posicion != -1:
    print(f"'{palabra}' aparece en la posición {posicion}")
else:
    print(f"'{palabra}' no aparece en la frase")
