"""
Crear clase Persona que tenga como atributos nombre, edad, sueldo
Un metodo para inicializar los atributos
Un metodo para mostrar los datos (si es mayor de edad o no
Un metodo que indique bonificacion en caso sea mayor de edad
Un metodo para saber los años de trabajo en la empresa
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

# >>>>>>>> Instanciando a 3 personas <<<<<<<<<<<<<
persona_1 = Persona("Ruben", 39, 3500, 48)
persona_2 = Persona("Raul", 23, 1850, 10)
persona_3 = Persona("Esther", 40, 3750, 50)

# --- Mostrando la información ---
for persona in [persona_1, persona_2, persona_3]:
        print("\n-------Mostrando informacion de la persona-----")
        persona.mostrar_datos()
        print(f"Bonificación: {persona.bonificacion():.2f} soles")
        persona.tiempo_trabajando()
