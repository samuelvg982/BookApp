

edad = [26, 40, 30, 25, 18, 19, 33, 38]

#for in

for i in edad:
    print(i)

    print("----------------")


#for con range
    for i in range(len(edad)):
        print(edad[i])

        
#usando comprension de listas
 
edad2 = [i for i in edad if i > 30]
print(edad2)

