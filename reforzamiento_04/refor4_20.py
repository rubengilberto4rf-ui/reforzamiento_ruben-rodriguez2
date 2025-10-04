"""
Programa que crea una funcion llamada funcion_indice (persona, indice) y dentro de la respectiva excepción
Debe arrojar persona= {'nombre':'Xavier', 'apellido':'Rodriguez', 'dni':'63325345'}
persona['profesion'] #El índice en este caso no existe
"""
#Creamos la funcion
def funciona_indice(persona, indice):
    try:
        # Como acceder al valor del diccionario
        valor = persona[indice]
        print(f"El valor de persona['{indice}'] es: {valor}")

    except KeyError:
        print(f"persona['{indice}']  # El índice en este caso no existe")

    except TypeError:
        print(f"Error: El índice '{indice}' no es del tipo correcto. "
              "Entonces asegúrate de ingresar un texto válido ene el diccionario.")


def main():
    persona = {'nombre': 'Xavier', 'apellido': 'Rodriguez', 'dni': '63325345'}

    print("Diccionario persona:", persona, "\n")

    # Primera condicion (ser válido o no)
    indice_1 = input("Ingrese el índice a buscar ")
    funciona_indice(persona, indice_1)

    # Segunda Condición (ser válido o no)
    indice_2 = input("\nIngrese otro índice a buscar en el diccionario: ")
    funciona_indice(persona, indice_2)

if __name__ == "__main__":
    main()

