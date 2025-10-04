#Modulo que contiene funciones (incluye random)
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
