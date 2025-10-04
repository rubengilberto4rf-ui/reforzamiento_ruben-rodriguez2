"""
Programa que crea una funcion division(a, b) que recibira dos numeros
e intentara devolver la división de a entre b
"""
#Creamos la funcion
def ingresar_valor(lista, indice, valor):
    try:
        # Validar que el valor sea entero
        if not isinstance(valor, int):
            raise TypeError("El dato ingresado no es un número entero")

        # Intentar insertar en la posición indicada
        lista[indice] = valor
        print(f"Valor {valor} insertado en la posición {indice}")
        print("Lista actualizada:", lista)

    except TypeError as e:
        print(f"Error: {e}. Solución: Ingresa un número entero válido.")

    except IndexError:
        print(f"Error: No es posible ingresar el dato en el índice {indice}, está fuera de rango. "
              f"Solución: Usa un índice entre 0 y {len(lista)-1}.")

#Ejecutamos la funcion
def main():
    lista = [2, 6, 10, 4, 5, 23, 1]
    print("Lista inicial:", lista, "\n")

    # Llamamos la función al menos 3 veces
    ingresar_valor(lista, 2, 99)
    ingresar_valor(lista, 10, 50)
    ingresar_valor(lista, 3, "hola")

if __name__ == "__main__":
    main()
