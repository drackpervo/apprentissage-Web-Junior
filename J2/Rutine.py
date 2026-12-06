def addition(nombre_1, nombre_2):
    solution = nombre_1 + nombre_2
    print(solution)
    print()

actif = True

while actif:
    nombre1 = int(input("Premier nombre : "))
    nombre2 = int(input("Deuxieme nombre : "))

    addition(nombre1, nombre2)

