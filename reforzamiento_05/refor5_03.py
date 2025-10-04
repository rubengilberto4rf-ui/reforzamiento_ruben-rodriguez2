"""
Crear clase llamada Alumno que tenga como atributos nombre, edad, nota final
Instanciar la clase por lo menos 4 veces
"""
#Crear clase Alumno
class Alumno:
    def __init__(self, nombre, edad, nota_final):
        self.nombre = nombre
        self.edad = edad
        self.nota_final = nota_final

    def imprimir_datos(self):
        print(f"Nombre: {self.nombre}, Edad: {self.edad}, Nota Final: {self.nota_final}")

    def resultado(self):
        if self.nota_final >= 13:
            print(f"{self.nombre} ha aprobado ")
        else:
            print(f"{self.nombre} ha desaprobado ")
# Instanciando 4 alumnos
alumno1 = Alumno("Ruben", 18, 13)
alumno2 = Alumno("Raul", 19, 12)
alumno3 = Alumno("Javier", 18, 17)
alumno4 = Alumno("Esther", 17, 11)

# Mostrando resultados
print("<<<<< Resultados de los alumnos >>>>>>")
for alumno in [alumno1, alumno2, alumno3, alumno4]:
    alumno.imprimir_datos()
    alumno.resultado()
    print(":::::::::::::::::::::::::::::")
