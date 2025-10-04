"""
Programa para mostrar la cantidad de digitos de un numero
"""

# Función que calcula la sumatoria de los dígitos de un número
def suma_digitos(numero):
    return sum(int(d) for d in str(numero))

# Función principal
def compara():
    # Pedir dos números positivos
    num1 = int(input("Ingrese el primer número positivo: "))
    num2 = int(input("Ingrese el segundo número positivo: "))

    # Validación
    if num1 <= 0 or num2 <= 0:
        print("❌ Ambos números deben ser positivos.")
        return

    # Calcular sumatoria de dígitos
    suma1 = suma_digitos(num1)
    suma2 = suma_digitos(num2)

    # Determinar cuál tiene mayor sumatoria de dígitos
    if suma1 > suma2:
        print(f"\nEl número con mayor sumatoria de dígitos es {num1} (suma = {suma1})")
    elif suma2 > suma1:
        print(f"\nEl número con mayor sumatoria de dígitos es {num2} (suma = {suma2})")
    else:
        print(f"\nAmbos números {num1} y {num2} tienen la misma sumatoria de dígitos ({suma1})")

    # Mostrar números cuya sumatoria de dígitos es menor que 10
    print("\nNúmeros cuya sumatoria de dígitos es menor que 10:")
    if suma1 < 10:
        print(f"{num1} (suma = {suma1})")
    if suma2 < 10:
        print(f"{num2} (suma = {suma2})")
    if suma1 >= 10 and suma2 >= 10:
        print("Ninguno de los dos tiene sumatoria menor que 10.")
#Para ejecutar la funcion (compara)
compara()



