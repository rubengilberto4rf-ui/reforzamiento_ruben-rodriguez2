"""
Crear clase Persona que contenga dos atributos: (nombre y edad)
Nombre y edad se agregaran por teclado en el constructor
Declarar una segunda clase llamada Empleado que herede de la clase Persona y agregue un atributo sueldo.
Crear metodo que indique si pagaras impuesto (10% de sueldo y si sueldo es superior a 4000 soles)
Instanciar la clase Empleado por lo menos con 3 empleados
"""
#Crear clase Persona
class Persona:
    def __init__(self):
        self.nombre = input("Ingrese el nombre: ")
        self.edad = int(input("Ingrese la edad: "))

#Crear clase Empleado que hereda de clase Persona
class Empleado(Persona):
    def __init__(self):
        super().__init__()
        self.sueldo = float(input("Ingrese el sueldo: "))

    def calcular_impuesto(self):
        if self.sueldo > 4000:
            return self.sueldo * 0.10
        else:
            return 0

    def mostrar_info(self):
        impuesto = self.calcular_impuesto()
        print(f"\nEmpleado: {self.nombre} | Edad: {self.edad}")
        print(f"Sueldo: S/. {self.sueldo:.2f}")
        print(f"Impuesto a pagar: S/. {impuesto:.2f}")

# >>>>>>>>>> Instanciando para 3 empleados <<<<<<<<<<<<
print("---------Registro de Empleado_1 -----------")
empleado_1 = Empleado()
empleado_1.mostrar_info()

print("\n-------- Registro de Empleado_2 --------------")
empleado_2 = Empleado()
empleado_2.mostrar_info()

print("\n----------Registro de Empleado_3 --------------")
empleado_3 = Empleado()
empleado_3.mostrar_info()

