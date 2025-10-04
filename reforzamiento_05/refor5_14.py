"""
Crear una función decoradora que dará los buenos días antes de
ejecutar una función llamada saludo_inicial(nombre) a ser decorada
“Buenos días NOMBRE son las HORA horas con MINUTOS minutos” y
luego de ser ejecutada lanzará un mensaje diciendo “Hasta luego
NOMBRE que tenga buen día”.
La función a decorar pedirá el nombre de una persona y retornará el
mensaje.
Usar la función decorada al menos 3 veces
"""

from datetime import datetime

# Función decoradora
def buenos_dias(func):
    def wrapper(nombre):
        hora_actual = datetime.now()
        hora = hora_actual.hour
        minutos = hora_actual.minute

        print(f"Buenos días {nombre}, son las {hora} horas con {minutos} minutos.")

        # Ejecutando la función decorada
        resultado = func(nombre)

        print(f"Hasta luego {nombre}, que tenga buen día.\n")
        return resultado

    return wrapper

# Función a decorar
@buenos_dias
def saludo_inicial(nombre):
    return f"¡Hola {nombre}! Bienvenido."

#Aplicando la funcion decoradora para 3 personas
print(saludo_inicial("Ruben"))
print(saludo_inicial("Raul"))
print(saludo_inicial("Esther"))

