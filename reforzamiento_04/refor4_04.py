"""
Crear diccionario de departamentos borral cualquiera y penultimo
"""
# Crear diccionario con 6 departamentos del país
departamentos = {
    1: "Arequipa",
    2: "Tacna",
    3: "Piura",
    4: "Ica",
    5: "Junín",
    6: "Iquitos"
}

print("Diccionario inicial:")
print(departamentos)

# Borrar un departamento (Tacna)
departamento_borrado = departamentos[2]
del departamentos[2]

print("\nDiccionario después de borrar un departamento:")
print(departamentos)

# Actualizar el penúltimo departamento (posición 5)
departamentos[5] = "Puno"

print("\nDiccionario después de actualizar el penúltimo departamento:")
print(departamentos)
# Comprobando ue el departamento borrado ya no existe en el diccionario
if departamento_borrado in departamentos.values():
    print(f"\nEl departamento {departamento_borrado} aún existe en el diccionario.")
else:
    print(f"\nEl departamento {departamento_borrado} ya no existe en el diccionario.")
