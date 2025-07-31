

opcion = int(input("Seleccione 1- registro, 2- login, 3- cerrar: "))
match opcion:
    case 1:
        print("Registro seleccionado")      
    case 2:
        print("Login seleccionado")
    case 3:
        print("Cerrando sesión")
    case _:
        print("Opción no válida")
        
             