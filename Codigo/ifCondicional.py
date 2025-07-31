
categoria_A = 4500
categoria_B = 18900
categoria_C = 50000

paciente = int(input("indique la categoria del paciente:\n 1: A \n 2: B \n 3: C"))

if paciente == 1:
    print(f"Cobro paciente = {categoria_A}")
elif paciente == 2:
    print(f"cobro pacinete = {categoria_B}")
elif paciente == 3:
    print(f"Cobro pacinete = {categoria_C}") 

else:
    print("Valida la categoria")