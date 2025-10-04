"""
Crear clase Figura que contenga un atributo de nombre de la figura
Crear otra clase llamada Rectangulo que heredea de figura. Pedira una base y altura y tiene:
Un metodo que devuelva el aarea y perimetro de este rectangulo
Crear otra clase llamada Circulo que hereda de Figura , pedira por parametro el radio y este tendra los metodos
que calculan el area y otro metodo el perimetro.
Instanciar la clase Figura minimo 4 veces
"""
# Definimos PI manualmente
PI = 3.1416

# Clase Figura (Clase padre)
class Figura:
    def __init__(self, nombre):
        self.nombre = nombre

# Clase Rectangulo que hereda de Figura
class Rectangulo(Figura):
    def __init__(self, base, altura):
        super().__init__("Rectángulo")
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

# Clase Circulo (que hereda de clase Figura)
class Circulo(Figura):
    def __init__(self, radio):
        super().__init__("Círculo")
        self.radio = radio

    def area(self):
        return PI * self.radio ** 2

    def perimetro(self):
        return 2 * PI * self.radio

#Ingresando Informacion de 2 rectangulo y 2 curculos
figuras = [
    Rectangulo(10, 3),
    Rectangulo(5, 3),
    Circulo(3),
    Circulo(6)
]

# Mostrando resultados
for figura in figuras:
    print(f"\n--- {figura.nombre} ---")
    if isinstance(figura, Rectangulo):
        print(f"Base: {figura.base}, Altura: {figura.altura}")
    else:
        print(f"Radio: {figura.radio}")

    print(f"Área: {figura.area():.2f}")
    print(f"Perímetro: {figura.perimetro():.2f}")
