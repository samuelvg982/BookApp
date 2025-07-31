name = "maRia"

name2 = name.lower().capitalize() #para que no quede con mala caligrafia y quede "Maria"
print(name2)
print(id(name))


print(chr(64)) #caracteres especiales 


#elif, if, else if  (simple, compuesto y anidado)
color = input("Elige un color (rojo, azul, verde): ").lower() #lower() es para organizar la ortografia a minuscula esta el 

if color == "rojo":
    print("Has elegido el color del amor ❤️")
elif color == "azul":
    print("Has elegido el color del cielo 🌌")
elif color == "verde":
    print("Has elegido el color de la naturaleza 🌿")
else:
    print("Color no reconocido.")
    
    


