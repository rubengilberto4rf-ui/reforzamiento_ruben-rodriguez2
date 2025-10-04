"""
Programa para saber cuantas letras tine el nombre solamente
"""
 #Función que cuenta cuántas letras tiene el nombre
def numero_letras(nombre_completo):
    # Separamos el nombre de los apellidos
    partes = nombre_completo.split()
    #Asegurando que el primero sea el nombre
    nombre = partes[0]
    return len(nombre)

# Programa que cuenta las letras
def contador():
    # Solicitando nombre y apellidos de dos personas
    persona_1 = input("Ingrese el nombre y los apellidos de la primera persona: ")
    persona_2 = input("Ingrese el nombre y los apellidos de la segunda persona: ")

    # Usar la función para cada persona y ver resultados
    letras_1 = numero_letras(persona_1)
    letras_2 = numero_letras(persona_2)
    print(f"\nEl nombre de la primera persona ({persona_1.split()[0]}) tiene {letras_1} letras.")
    print(f"El nombre de la segunda persona ({persona_2.split()[0]}) tiene {letras_2} letras.")

    # Uso de condicional para saber quién tiene más letras
    if letras_1 > letras_2:
        print(f"\n{persona_1.split()[0]} tiene el nombre con mayor número de letras.")
    elif letras_2 > letras_1:
        print(f"\n{persona_2.split()[0]} tiene el nombre con mayor número de letras.")
    else:
        print("\nLos nombres tienen igual numero de letras en sus nombre.")

# Ejecutar el programa
contador()


