init = int(input("Ingrese 1 para comenzar, 0 para detener: "))

categoria_A = 4500
categoria_B = 18900
categoria_C = 50000

while init == 1:
    paciente = int(input("Indique la categoría del paciente:\n 1: A \n 2: B \n 3: C\n"))  

    if paciente == 1:
        print(f"Cobro paciente = {categoria_A}")
    elif paciente == 2:
        print(f"Cobro paciente = {categoria_B}")
    elif paciente == 3:
        print(f"Cobro paciente = {categoria_C}") 
    else:
        print("Categoría no válida.")

    # Preguntar si desea continuar
    init = int(input("Ingrese 1 para continuar, 0 para detener: "))

    
    