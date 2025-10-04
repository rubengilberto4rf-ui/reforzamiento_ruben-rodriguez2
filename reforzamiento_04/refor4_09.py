# Programa para gestionar las facturas de una empresa -Area contable

# Diccionario inicial (facturas iniciales y sus valores)
facturas = {
    "00051": 20555.00,
    "00052": 17550.50,
    "00053": 8670.45,
    "00054": 6430.00
}

while True:
    print("\n<<<<<<<<<<Procesamiento de Facturas de empres Redox.SRL >>>>>>>>>>>")
    print("1. Registrar nueva factura")
    print("2. Pagar una factura")
    print("3. Mostrar facturas pendientes")
    print("4. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        # Registro de Factura nueva
        num_factura = input("Ingresar el número de factura: ")
        if num_factura in facturas:
            print("La factura ya existe en el registro.")
        else:
            costo = float(input("Ingrese el coste de la factura: "))
            facturas[num_factura] = costo
            print("Factura registrada con éxito.")

    elif opcion == "2":
        # Pagado de una factura
        num_factura = input("Ingrese el número de factura a cancelar: ")
        if num_factura in facturas:
            del facturas[num_factura]
            print(f"La factura {num_factura} ya está cancelada.")
        else:
            print("El número de factura no existe.")

    elif opcion == "3":
        # Mostrar facturas pendientes
        if facturas:
            print("\nFacturas pendientes:")
            for num, costo in facturas.items():
                print(f"Factura {num}: S/ {costo}")
        else:
            print("No hay facturas pendientes.")

    elif opcion == "4":
        print("Saliendo del sistema de gestión de facturas...")
        break

    else:
        print("Opción no válida. Intente de nuevo.")
