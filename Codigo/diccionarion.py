
customer = {"Id" : 999999999, "Nombre" : "Samuel"}

customer2 = {9999999999 : ["Samuel", "Valbuena", 1500000], 4545454545 : ["Maria", "Lopez", 20000000]}


# Para acceder a un elemento del diccionario
print(customer2.get(9999999999))   #muestra el valor de la llave 9999999999 que es samuel

#Agregar elementos a la lista:
customer2[111111111] = ["Luis", "Garcia", 3000000]  #agrega un nuevo elemento al diccionario
print(customer2)

#Recorrer un diccionario
for i, j in customer2.items():  
    print(f"Id: {i}, Nombre: {j[0]}, Apellido: {j[1]}, Salario: {j[2]}")
    print("----------------")

 