"""
Creando un archivo principal (main.py) donde importará a un módulo
(operaciones.py) el cuál contendrá las siguientes funciones:
- Una función que genere 30 números enteros aleatorios entre 0 y
100, y muestre en pantalla esta lista de números aleatorios
- Otra función que ordene los valores de una lista y volver a mostrarla
en pantalla
- Otra función que me indicará cuál es el mayor de todos estos
números de la lista
Uso de la función random:
#modulo funciones operaciones_2.py
import random

def generar_numeros():
    numeros = [random.randint(0, 100) for _ in range(30)]
    print("Lista generada de números aleatorios:")
    print(numeros)
    return numeros

def ordenar_lista(numeros):
    numeros_ordenados = sorted(numeros)
    print("\nLista ordenada de menor a mayor:")
    print(numeros_ordenados)
    return numeros_ordenados

def numero_mayor(numeros):
    mayor = max(numeros)
    print(f"\nEl número mayor de la lista es: {mayor}")
    return mayor

"""

from operaciones_2 import generar_numeros, ordenar_lista, numero_mayor

print(">>>>>>>>> Comienzo del proceso <<<<<<<<<<<<<")

# Lista de 30 números aleatorios
lista = generar_numeros()

# Ordenar numeros de lista
lista_ordenada = ordenar_lista(lista)

# Obtener el número mayor de la lista
numero_mayor(lista_ordenada)

print("\nFin de la ejecucion")


