"""
Crear clase PersonaPrestamo que tenga como atributos nombre, edad, sueldo
Esta clase hereda la clase anterior (clase Persona)
Un metodo para indicar si la perona esta apta para prestamo (si esta mas de 12 meses trabajando)
Un metodo para indicar en caso estas apta que recibiras 10 veces tu sueldo como prestamo
Instanciar la clase por lo menos con 3 personas
"""
#Crear clase Persona
class Persona:
    def __init__(self, nombre, edad, sueldo, meses_trabajados):
        self.nombre = nombre
        self.edad = edad
        self.sueldo = sueldo
        self.meses_trabajados = meses_trabajados

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}, Sueldo: {self.sueldo} soles")
        if self.edad >= 18:
            print("Es mayor de edad ")
        else:
            print("Es menor de edad ")

    def bonificacion(self):
        if self.edad >= 18:
            return self.sueldo * 0.20
        else:
            return 0

    def tiempo_trabajando(self):
        print(f"{self.nombre} ha trabajado {self.meses_trabajados} meses en la empresa.")


# Creando nueva clase PersonaPrestamo que hereda de clase Persona
class PersonaPrestamo(Persona):
    def evaluar_prestamo(self):
        if self.meses_trabajados > 12 and self.edad > 25:
            print(f"{self.nombre} está APTO para el préstamo ")
            return True
        else:
            print(f"{self.nombre} NO está apto para el préstamo ")
            return False

    def otorgar_prestamo(self):
        if self.evaluar_prestamo():
            cantidad_prestamo = self.sueldo * 10
            print(f"Préstamo aprobado: Se otorgarán {cantidad_prestamo:.2f} soles ")
        else:
            print("No es posible otorgar préstamo.")


# <<<<<< Instanciando 3 personas para probar >>>>>>>
print("\n=== Caso pesona 1 ===")
persona_1 = PersonaPrestamo("Ruben", 39, 3500, 48)
persona_1.mostrar_datos()
persona_1.otorgar_prestamo()

print("\n=== Caso persona 2 ===")
persona_2 = PersonaPrestamo("Raul", 23, 1850, 10)
persona_2.mostrar_datos()
persona_2.otorgar_prestamo()

print("\n=== Caso persona 3 ===")
persona_3 = PersonaPrestamo("Esther", 40, 3750, 50)
persona_3.mostrar_datos()
persona_3.otorgar_prestamo()
