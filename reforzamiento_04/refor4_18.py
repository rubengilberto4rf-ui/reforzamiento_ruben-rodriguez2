"""
Programa que crea una funcion division(a, b) que recibira dos numeros
e intentara devolver la división de a entre b
"""

def main():
    # Función interna para división segura con las excepciones
    def division_segura(a, b):
        try:
            # Validamos que los datos sean numéricos
            a = float(a)
            b = float(b)

            # Intentamos la división
            resultado = a / b
            print(f"Resultado de {a} / {b} = {resultado}")

        except ValueError:
            print("Error: Entrada no numérica")

        except ZeroDivisionError:
            print("Error: no puedes dividir entre cero")

        finally:
            print("Operación finalizada\n")

    # Ejecutamos la función al menos 3 veces
    for i in range(3):
        print(f"\n<<<<<<<<<<<Operación>>>>>>>>> {i+1}")
        a = input("Ingrese el primer número: ")
        b = input("Ingrese el segundo número: ")
        division_segura(a, b)


# Ejecutar programa principal
if __name__ == "__main__":
    main()

