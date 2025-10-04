"""
Crear clase llamada Circulo que contenga radio en su constructor y contenga metodo area.
Devuelve el area, perimetro del circulo, debe pedir el radio
"""
#Crear clase Circulo

import math

class Circulo:
    def __init__(self, radio=0):
        self.radio = radio

    def pedir_radio(self):
        try:
            self.radio = float(input("Ingrese el radio del círculo en metros: "))
        except ValueError:
            print("Error: Debe ingresar un número válido.")

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio


# Instancias 2 veces la clase Circulo
print("<<<< Círculo_1 >>>>>")
circulo1 = Circulo()
circulo1.pedir_radio()
print(f"Área: {circulo1.area():.2f} m2")
print(f"Perímetro: {circulo1.perimetro():.2f} m")

print("\n<<<<<< Círculo_2 >>>>>")
circulo2 = Circulo(3)  # Se instancia directamente con un valor
print(f"Radio: {circulo2.radio} m")
print(f"Área: {circulo2.area():.2f} m2")
print(f"Perímetro: {circulo2.perimetro():.2f} m")

