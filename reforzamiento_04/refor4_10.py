"""
Programa considerando Strings para buscar palabra y precisar cuantos caracteres tiene
"""

# Ingresar la frase
frase = input("Ingrese una frase: ")

# Dividir la frase en palabras
palabras = frase.split()

# Encontrar la palabra más larga
palabra_grande = max(palabras, key=len)

# Mostrar resultados
print(f"\nLa palabra con más caracteres es: '{palabra_grande}' - {len(palabra_grande)} caracteres")

