"""
Programa para mostrar los cuadrados de los numeros
"""
# Función de cuadrados para los dos números
def cuadrados(n1, n2):
    # Aseguramos el orden (del menor al mayor)
    inicio = min(n1, n2) + 1
    fin = max(n1, n2)

    print(f"\nLos cuadrados de los números entre {n1} y {n2} son:")
    for n in range(inicio, fin):
        print(f"{n}^2 = {n**2}")

# Programa principal
def calculo_cuadrados():
    # Pedir dos números al usuario
    a = int(input("Ingrese el primer número: "))
    b = int(input("Ingrese el segundo número: "))

    # Llamar a la función
    cuadrados(a, b)

# Ejecutar programa
calculo_cuadrados()




