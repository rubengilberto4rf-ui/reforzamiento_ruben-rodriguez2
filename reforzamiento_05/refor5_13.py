"""Creando un archivo principal (main.py) donde importará a un módulo
(operaciones.py) el cuál contendrá las siguientes funciones:
- Una función que realizará la carga de un valor entero y que verifique
que solamente tiene que ser numérico
- Una función que mostrará por pantalla la raíz cuadrada de dicho valor
- Y otra función que calculará el valor elevado al cuadrado y al cubo de dicho número, puedes devolver un diccionario o una lista
- Utilizar el módulo math de python.
Modulo de funciones (operaciones_3.py)
import math

def cargar_entero():
    while True:
        valor = input("Ingrese un número entero: ")
        if valor.isdigit():  # Verifica que solo contenga dígitos
            return int(valor)
        else:
            print("Error: Solo se permiten números enteros. Intente nuevamente.")

def mostrar_raiz(valor):
    raiz = math.sqrt(valor)
    print(f"La raíz cuadrada de {valor} es: {raiz:.2f}")
    return raiz

def potencias(valor):
        resultados = {
            "cuadrado": math.pow(valor, 2),
            "cubo": math.pow(valor, 3)
        }
        print(f"El numero {valor} elevado al cuadrado es: {resultados['cuadrado']:.2f}")
        print(f"El numero {valor} elevado al cubo es: {resultados['cubo']:.2f}")
        return resultados

"""
from operaciones_3 import cargar_entero, mostrar_raiz, potencias

print("=== INICIO DEL PROCESO ===")

numero = cargar_entero()
mostrar_raiz(numero)
potencias(numero)

print("=== PROCESO FINALIZADO ===")


