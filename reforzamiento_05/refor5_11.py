"""
Creando un archivo principal (main.py) donde llamará a un módulo
(operaciones_2.py) el cuál contendrá las siguientes funciones:
- La primera función cargará a 3 números enteros que pedirá al
usuario que ingrese por consola un valor.
- La segunda función solamente obtendrá la media de estos valores.
- La última función te indicará cuál es el mayor de los 3 números
- Desde el archivo principal importar al módulo y las funciones
correspondiente usando las funciones anteriormente creadas en el
módulo.
- Usarlo al menos para 3 casos distintos.
"""
# main.py

from operaciones import cargar_numeros, calcular_media, numero_mayor

print("=== CASO 1 ===")
numeros = cargar_numeros()
print(f"Números ingresados: {numeros}")
print(f"Media: {calcular_media(numeros)}")
print(f"Mayor: {numero_mayor(numeros)}\n")

print("=== CASO 2 ===")
numeros = cargar_numeros()
print(f"Números ingresados: {numeros}")
print(f"Media: {calcular_media(numeros)}")
print(f"Mayor: {numero_mayor(numeros)}\n")

print("=== CASO 3 ===")
numeros = cargar_numeros()
print(f"Números ingresados: {numeros}")
print(f"Media: {calcular_media(numeros)}")
print(f"Mayor: {numero_mayor(numeros)}")

