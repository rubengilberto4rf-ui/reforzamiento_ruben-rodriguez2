"""
Crear clase Agenda que administrara contactos. Dentro de una lista se debe almacenar un diccionario para cada contacto,
el telefono, email, y DNI, debe tener lo siguiente:
Un metodo para añadir contacto , mostrar contacto y buscar contacto (por DNI)
Instanciar la clase por lo menos con 4 personas
"""
#Crear clase Agenda
class Agenda:
    def __init__(self):
        self.contactos = []

    def añadir_contacto(self, nombre, telefono, email, dni):
        contacto = {
            'nombre': nombre,
            'telefono': telefono,
            'email': email,
            'dni': dni
        }
        self.contactos.append(contacto)
        print(f"Contacto '{nombre}' agregado.")

    def mostrar_contactos(self):
        if not self.contactos:
            print("La agenda está vacía.")
        else:
            print("\nLista de contactos:")
            for c in self.contactos:
                print(f"Nombre: {c['nombre']} | Teléfono: {c['telefono']} | Email: {c['email']} | DNI: {c['dni']}")

    def buscar_contacto(self, dni):
        for c in self.contactos:
            if c['dni'] == dni:
                print(f"\nContacto encontrado:")
                print(f"Nombre: {c['nombre']} | Teléfono: {c['telefono']} | Email: {c['email']} | DNI: {c['dni']}")
                return
        print(f"\nNo se encontró ningún contacto con DNI {dni} en la agenda")

# >>>>>> Ejecucuion de la clase Agenda <<<<<<<<<<<
agenda = Agenda()

# Agregando 4 contactos
agenda.añadir_contacto("Luis", "997667945", "luishh@gmail.com", 44234239)
agenda.añadir_contacto("Milagros", "997654687", "milagros19c@gmail.com", 43423211)
agenda.añadir_contacto("Esther", "912345678", "esther21@gmail.com", 40123456)
agenda.añadir_contacto("Javier", "945678321", "javier45@gmail.com", 40112273)

# Mostrar todos los contactos
agenda.mostrar_contactos()

# Búsquedas en agenda (uno existe y otro no)
agenda.buscar_contacto(43423211)
agenda.buscar_contacto(40123455)
