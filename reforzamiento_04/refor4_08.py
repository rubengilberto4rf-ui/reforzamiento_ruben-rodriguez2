"""programa para ingresar alulnos con su nota y obtener la media
"""

# Numero de alumnos
total = int(input("Ingrese el numero de estudiantes: "))

# Crear diccionario alumnos
alumnos = {}

# Ingresar nombres con sus respectivas notas
for i in range(total):
    nombre = input(f"Ingrese el nombre del alumno {i+1}: ")
    nota = float(input(f"Ingrese la nota de {nombre}: "))
    alumnos[nombre] = nota

# Imprimiendo alumnos con sus notas
print("\nListado de alumnos con sus notas:")
for nombre, nota in alumnos.items():
    print(f"{nombre} tiene la nota de {nota}")

# Para imprimir la media de las notas de los alumnos
media = sum(alumnos.values()) / len(alumnos)

print(f"\nLa media de las notas es: {media:.2f}")


