"""
Haciendo el uso de *args y **kwargs aplicarlo debidamente para
decorar una función que recibirá 6 argumentos los cuales se
multiplicarán entre ellos (3 de ellos serán usado con **kwargs)
Mensaje previo al usar el decorador “Está por ejecutarse la función” y
mensaje luego de usar el decorador “La función ha sido ejecutado
correctamente”
Usar la función decorada al menos 3 veces
"""

# Decorador que usa *args y **kwargs
def mensaje_ejecucion(func):
    def multip(*args, **kwargs):
        print("Está por ejecutarse la función...")
        resultado = func(*args, **kwargs)
        print("La función ha sido ejecutado correctamente.\n")
        return resultado
    return multip

# Función decorada que recibe 6 argumentos (3 en args y 3 en kwargs)
@mensaje_ejecucion
def multiplicar_seis(a, b, c, **kwargs):
    d = kwargs.get("d")
    e = kwargs.get("e")
    f = kwargs.get("f")
    resultado = a * b * c * d * e * f
    print(f"Resultado de la multiplicación: {resultado}")
    return resultado

# Usando 3 veces la funcion decorada
multiplicar_seis(3, 3, 3, d=3, e=2, f=3)
multiplicar_seis(7, 8, 9, d=3, e=2, f=2)
multiplicar_seis(3, 1, 6, d=5, e=4, f=7)

