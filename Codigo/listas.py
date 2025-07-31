# Las listas en python son mutables
#Aceptan diferentes tipos e datos
#Tienen metodos que permiten manipularlas 
#Son iterables




customer = [999999999, "Pepito", "Perez", 1450000, True]


print(type(customer))

#Para acceder a un elemento de la lista
print(customer[4])

#Si quiero agregar un elemento nuevo
customer.append("samuel@gmail.com")

print(customer[5])

#Agregar en una posicion especifica se puede crear un espacio entre ellos si es posible
customer.insert(4, "Samuel")
print(customer[4])

#print(customer)


#Como saber el tamaño de la lista
#print(len(customer))


#como recorrer una lista usando usando un while

contar = 0

while contar < len(customer):
    print(customer[contar])
    contar += 1