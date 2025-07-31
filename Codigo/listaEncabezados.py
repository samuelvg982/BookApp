
encabezado = ["Identificacion", "Nombre", "Apellido", "Salario", "Telefono", "Activo", "correo"]

customer = []


id = int(input("Ingrese su id: "))
customer.append(id)
nombre = input("Ingrese su nombre: ")
customer.append(nombre)
apellido = input("Ingrese su apellido: ")
customer.append(apellido)
salario = float(input("Ingresa su salario: "))
customer.append(salario)
telefono = int(input("Ingrese su telefono: "))
customer.append(telefono)
activo = input("Esta activo? (True/False): ")
customer.append(activo)
correo = input("Ingrese su correo: ")
customer.append(correo)

for i in range(len(encabezado)):
    for j in range(len(customer)):
        if i == j:
            print(f"{encabezado[i]}: {customer[j]}")
            continue
    print("----------------")
    

