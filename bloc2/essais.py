#1----
nombre=int(input("Donner un nombre: "))
if nombre%2==0:
    print("le nombre est pair")
else:
    print("le nombre est impaire")

#2_____  17-> impair /18->pair/19->impair
#3___
note=16
if note>=10:
    print("bien")
elif note >=14:
    print("Tres bien")
else:
    print("non admis")
    # 16 donne bien , car premiere condition est vraie 16>=10 donc on a pas retenu la 2 eme condition

#4---
Note=21
if Note>=0 and Note<=20:
    print("Note entre 0 et 20")
else:
    print("non")


