"""
Programa para sumar dígitos de un numero ingresado
"""

# Función que suma los dígitos de un número
def digitos(numero):
    return sum(int(d) for d in str(numero))

def calculo_digitos():
    num = int(input("Ingrese un número: "))
    digitos_tot = digitos(num)
    print(f"La suma de los dígitos de {num} es: {digitos_tot}")

# Ejecutar funcion
calculo_digitos()

