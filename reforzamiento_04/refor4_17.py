"""
Programa que permita aceptar por parametros dos valores, una lista donde los valores seran llenados.
Mostrar lista original y numero eliminado
"""

# Función que elimina un valor de la lista
def eliminar_valor(lista, valor):
    lista_actualizada = lista.copy()  # copiamos para no modificar la lista original
    if valor in lista_actualizada:
        lista_actualizada.remove(valor)
    return lista_actualizada

# Programa que ejecute condiciones
def main():
    # Ingresar la lista de números e imprimir
    lista = []
    n = int(input("¿Cuántos elementos contendrá la lista? "))
    for i in range(n):
        num = int(input(f"Ingrese el número {i+1}: "))
        lista.append(num)
    print(f"\nLista original: {lista}")

    # Para ingresar el valor a eliminar
    valor = int(input("Ingrese el valor que desea eliminar de la lista: "))

    # ejecutamos el programa y ver resultados
    lista_actualizada = eliminar_valor(lista, valor)
    print(f"\nNúmero eliminado: {valor}")
    print(f"Lista actualizada: {lista_actualizada}")

# Ejecutando el programa
main()

