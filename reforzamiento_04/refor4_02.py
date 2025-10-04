"""
Crear diccionario y agregar dni
"""
personal = {"nombre": "Ruben", "edad": 59, "salario": 3500}

#agregando key a diccionario
personal["dni"] = "70456789"
#Dar salario + dni
print("Salario:",personal["salario"])
print("DNI:",personal["dni"])
#Eliminando edad e imprimiendo diccionario actual
del personal["edad"]
print("Diccionario actualizado {}".format(personal))

