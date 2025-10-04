"""
Crear clase Soldado para un juego sobre un mapa, con atributos: posicion X y posición Y, que inicia en 0.
Debe tener lo siguiente:
Un metodo para caminar hacia el eje X en donde se se indique cuantos pasos daráy otra clase que le permita caminar
por el eje Y, en caso indique numero negativo debe indicar que solo debe llegar hasta el 0.
Un metodo adicional que irá guardando los pasos dados dentro de una lista, este debe dar el historial
del moviento del soldado (en X y Y)
Instanciar un minimo de 5 movimientos
"""
# Crear clase Soldado
class Soldado:
    def __init__(self, nombre):
        self.nombre = nombre
        self.pos_x = 0
        self.pos_y = 0
        self.historial = []  # Guardará los movimientos realizados

    def caminar_x(self, pasos):
        posicion_anterior = self.pos_x
        self.pos_x += pasos
        if self.pos_x < 0:  # No puede bajar de 0
            self.pos_x = 0
        self.historial.append(f"Movió en X desde {posicion_anterior} hasta {self.pos_x}")

    def caminar_y(self, pasos):
        posicion_anterior = self.pos_y
        self.pos_y += pasos
        if self.pos_y < 0:  # No puede bajar de 0
            self.pos_y = 0
        self.historial.append(f"Movió en Y desde {posicion_anterior} hasta {self.pos_y}")

    def mostrar_posicion(self):
        print(f"{self.nombre} está en la posición X={self.pos_x}, Y={self.pos_y}")

    def mostrar_historial(self):
        print(f"\nHistorial de movimientos de {self.nombre}:")
        for movimiento in self.historial:
            print(f" - {movimiento}")

# -------------------- PRUEBA --------------------

soldado1 = Soldado("Ironman")

# Realizamos 5 movimientos
soldado1.caminar_x(7)
soldado1.caminar_y(5)
soldado1.caminar_x(-2)   # No debe bajar de 0
soldado1.caminar_y(-3)   # Tampoco debe bajar de 0
soldado1.caminar_x(6)

# Mostrar posición final e historial
soldado1.mostrar_posicion()
soldado1.mostrar_historial()



