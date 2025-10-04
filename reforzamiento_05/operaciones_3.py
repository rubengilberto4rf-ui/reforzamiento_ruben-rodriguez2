#Modulo de funciones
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


