paciente = {}

while True:
    print("\n--- MENÚ ---")
    print("1. Ingresar datos del paciente")
    print("2. Imprimir datos del paciente")
    print("3. Salir")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        paciente["identificacion"] = input("Ingrese la identificación: ")
        paciente["nombre"] = input("Ingrese el nombre: ")
        paciente["apellido"] = input("Ingrese el apellido: ")
        paciente["tipo_consulta"] = input("Ingrese el tipo de consulta: ")
        paciente["valor_pagar"] = input("Ingrese el valor a pagar: ")
        print("Datos guardados correctamente.")
    elif opcion == "2":
        if paciente:
            print("\n--- DATOS DEL PACIENTE ---")
            print(f"Identificación: {paciente.get('identificacion', '')}")
            print(f"Nombre: {paciente.get('nombre', '')}")
            print(f"Apellido: {paciente.get('apellido', '')}")
            print(f"Tipo de consulta: {paciente.get('tipo_consulta', '')}")
            print(f"Valor a pagar: {paciente.get('valor_pagar', '')}")
        else:
            print("No hay datos de paciente ingresados.")
    elif opcion == "3":
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida.")