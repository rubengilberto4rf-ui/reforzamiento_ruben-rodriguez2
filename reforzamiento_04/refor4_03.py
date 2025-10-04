"""
Crear diccionario y agregar dni
"""
personal = {"nombre": "Ana", "edad": 21, "salario": 3500}

#Convertir diccionario a lista mostrar lista y tipo de datos
lista_personal = list(personal.items())
print ("diccionario original: {}".format(personal))
print("diccionario convertido en lista: {}".format(lista_personal))
print("\nEl tipo de dato en la lista es:", type(lista_personal))

