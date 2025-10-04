"""
Programa que crea una funcion saluda (nombre , dia , mes , anio), y al final indicar Opercion finalizada
"""
#Creamos la funcion
def saluda_fecha(nombre, dia, mes, anio):
    try:
        # Validar que el nombre no sea numérico
        if nombre.isdigit():
            raise ValueError("El nombre no debe ser numérico. Por favor ingresa un texto válido.")

        # Validar que dia, mes y anio sean números
        if not (dia.isdigit() and mes.isdigit() and anio.isdigit()):
            raise TypeError("El día, mes y año deben ser números enteros. Por favor ingresa solo números.")

        # Convertir a enteros
        dia = int(dia)
        mes = int(mes)
        anio = int(anio)

        # Diccionario para meses
        meses = {
            1: "enero", 2: "febrero", 3: "marzo", 4: "abril",
            5: "mayo", 6: "junio", 7: "julio", 8: "agosto",
            9: "septiembre", 10: "octubre", 11: "noviembre", 12: "diciembre"
        }

        if mes not in meses:
            raise IndexError("El mes ingresado no existe. Ingresa un número entre 1 y 12 segun el mes.")

        # Haciendo el mensaje a comunicar
        cadena = f"Hello {nombre}, hoy estamos {dia:02d} de {meses[mes]} del {anio}"
        print(cadena)

    except ValueError as ve:
        print("Error:", ve)

    except TypeError as te:
        print("Error:", te)

    except IndexError as ie:
        print("Error:", ie)

    finally:
        print("Operación finalizada\n")


def main():
    # Llamadas a la función (3 veces mínimo, incluyendo errores)
    print(">>>>>>>>> 1ra Ejecución (caso valido)<<<<<<<<<<<")
    saluda_fecha("Leonardo", "04", "8", "2025")

    print(">>>>>>>>> 2da Ejecución (error en nombre numerico)<<<<<<<<<<<")
    saluda_fecha("123", "04", "8", "2025")
    print(">>>>>>>>> 3ra Ejecución (error en mes no numerico)<<<<<<<<<<<")
    saluda_fecha("Lucia", "15", "trece", "2024")

if __name__ == "__main__":
    main()

