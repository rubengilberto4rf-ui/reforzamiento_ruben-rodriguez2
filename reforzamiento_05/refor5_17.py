"""
Queremos consumir un JSON que se encuentra alojado en la nube el cual
nos traerá los datos de una persona como la edad, nombre, email, dirección o
nombre de la compañía en donde trabaja.
La url a consumir usando Python es la siguiente:
https://jsonplaceholder.typicode.com/users
Obtener respectivamente los valores necesarios para formar la siguiente
oración:
Bienvenido “nombre” “apellido”, usted tiene “edad” años. El correo que nos
proporcionó es “correo” y la compañía actual donde trabaja se llama
“nombreCompañía”. Dentro de sus datos también encontramos una website
que es: “nombreWeb”
Finalmente agregar un usuario al json obtenido, pero sólo con los datos de
nombre, apellido, edad y compañía donde trabaja y finalmente mostrarlo en
consola (sólo ese usuario nuevo)
"""

import requests
import random

# Acceso a JSON desde la URL (https://jsonplaceholder.typicode.com/users)
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)

if response.status_code == 200:
    usuarios = response.json()

    # Accediendo al primer usuario de ejemplo
    usuario = usuarios[0]

    nombre_completo = usuario["name"]
    partes_nombre = nombre_completo.split(" ", 1)
    nombre = partes_nombre[0]
    apellido = partes_nombre[1] if len(partes_nombre) > 1 else "Desconocido"

    correo = usuario["email"]
    compania = usuario["company"]["name"]
    website = usuario["website"]

    # Por no tener edad (en JSON) procedemos a la funcion aleatoria (random)
    edad = random.randint(20, 60)

    # Mostrando la oración solicitada
    print(f'Bienvenido {nombre} {apellido}, usted tiene {edad} años.')
    print(f'El correo que nos proporcionó es {correo} y la compañía actual donde trabaja se llama {compania}.')
    print(f'Dentro de sus datos también encontramos una website que es: {website}')

    # Agregando nuevo usuario con datos básicos
    nuevo_usuario = {
        "nombre": "Juan",
        "apellido": "Soto",
        "edad": 47,
        "compania": "Amazon S.A."
    }

    usuarios.append(nuevo_usuario)

    # 5. Mostrar en consola solo el usuario nuevo
    print("\n--- Nuevo usuario agregado ---")
    print(nuevo_usuario)

else:
    print("No se pudo obtener el JSON desde la URL.")



