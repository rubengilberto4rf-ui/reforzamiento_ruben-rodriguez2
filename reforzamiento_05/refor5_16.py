"""
Crear un decorador conteo_parametros(funcion) donde imprimirá la
cantidad de argumentos que tiene la función a decorar usando *args y
**kwargs.
Mensaje previo “La cantidad de argumentos que tiene la función es”
mensaje post “La función decoradora terminó de ejecutarse
correctamente”
Ejemplo: Al usar una función suma que creamos:
suma(4, 1, 10, 2, 50, 64)
Salida:
“La cantidad de argumentos que tiene la función es 5”
“La función decoradora terminó de ejecutarse correctamente”
Consideración:
Todos los parámetros ingresados deben ser enteros, caso sean String
alguno de ellos indicar al usuario: “Solo está admitido datos enteros,
no se podrá realizar la suma”
Usar la función al menos 3 veces
"""

#Funcion decoradora (conteo_parametros)

def conteo_parametros(funcion):
    def wrapper(*args, **kwargs):
        # Contabilizando el total de argumentos
        total_args = len(args) + len(kwargs)
        print(f"La cantidad de argumentos que tiene la función es {total_args}")

        #Admitiendo solo argumentos enteros
        for valor in list(args) + list(kwargs.values()):
            if not isinstance(valor, int):
                print("Solo está admitido datos enteros, no se podrá realizar la operación")
                print("La función decoradora terminó de ejecutarse correctamente\n")
                return

        # Ejecutando la función decorada
        resultado = funcion(*args, **kwargs)
        print(f"Resultado de la función: {resultado}")
        print("La función decoradora terminó de ejecutarse correctamente\n")
        return resultado

    return wrapper

# Función a decorar
@conteo_parametros
def suma(*numeros):
    return sum(numeros)

# Aplicando para 3 casos la función decoradora (2 validos y 1 invalido por string)
suma(4, 1, 10, 2, 50, 64)
suma(3, 7, 2, 7, 6)
suma(2, "curso python", 5)


