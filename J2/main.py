import random

#Choix du nombre de test


choix = input("Entrer le nombre a tester ")
choix = int(choix)


machine = random.randrange(0, 9)


if choix == machine:
    print("Bien fait")

elif choix > machine:
    print("Trop grand")

else:
    print("Trop petit")
    