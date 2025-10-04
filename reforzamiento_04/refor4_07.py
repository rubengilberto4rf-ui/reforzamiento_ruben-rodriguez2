"""programa para hacer una agenda (nombre y telefonos)
"""

# Crear diccionario (agenda)
agenda = {}

# Cantidad de contactos a ingresar
cantidad = int(input("¿Cuántos contactos deseas registrar?: "))

# Ingresar contactos
for i in range(cantidad):
    nombre = input(f"Ingrese el nombre de la persona {i+1}: ")
    telefono = input(f"Ingrese el número de teléfono de {nombre}: ")
    agenda[nombre] = telefono

# Mostrar agenda completa
print("\nAgenda registrada:")
for nombre, telefono in agenda.items():
    print(f"{nombre}: {telefono}")

# Buscar un contacto por nombre
buscar = input("\nIngrese el nombre de la persona a buscar en la agenda: ")

if buscar in agenda:
    print(f"{buscar} está registrado con el número {agenda[buscar]}")
else:
    print("No se encuentra registrado en la agenda")


