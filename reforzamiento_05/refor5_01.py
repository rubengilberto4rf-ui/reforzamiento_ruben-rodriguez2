"""
Crear clase Empleado que se pueda ingresar nombre, apellido y edad
Comprobar los metodos instanciados para al menos 3 empleados
"""
#Crear clase Empleado
class Empleado:
    def __init__(self):
        self.datos = {}

    def ingresar_datos_personales(self):
        self.datos["nombre"] = input("Ingrese el nombre: ")
        self.datos["apellido"] = input("Ingrese el apellido: ")
        self.datos["edad"] = input("Ingrese la edad: ")

    def ingresar_sueldo(self):
        self.datos["sueldo"] = input("Ingrese el sueldo actual: ")

    def mostrar_informacion(self):
        print("\nInformación del empleado:")
        print(self.datos)

#Comprobando instancia de clase para 3 empleados

print("<<<<<<< Registro del Empleado_1 >>>>>>>>>>")
empleado1 = Empleado()
empleado1.ingresar_datos_personales()
empleado1.ingresar_sueldo()
empleado1.mostrar_informacion()

print("\n<<<<<<< Registro del Empleado_2 >>>>>>>>>>")
empleado2 = Empleado()
empleado2.ingresar_datos_personales()
empleado2.ingresar_sueldo()
empleado2.mostrar_informacion()

print("\n<<<<<<< Registro del Empleado_3 >>>>>>>>>>")
empleado3 = Empleado()
empleado3.ingresar_datos_personales()
empleado3.ingresar_sueldo()
empleado3.mostrar_informacion()