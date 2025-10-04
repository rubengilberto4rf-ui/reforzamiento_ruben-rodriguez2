"""
Programa para contar cuantas veces aparece cada vocal en la oración
"""

# Ingreso de la oración
frase = input("Ingrese una oración: ")

# Convertir las frases a minusculas
frase = frase.lower()

# Lista de vocales
vocales = "aeiou"

# Contar cada vocal
for v in vocales:
    print(f"{v}: {frase.count(v)}")

