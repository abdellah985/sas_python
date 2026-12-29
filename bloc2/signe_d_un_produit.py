nombre1=int(input("Premier Nombre: "))
nombre2=int(input("Deuxieme Nombre: "))
if (nombre1>0 and nombre2>0) or (nombre2<0 or nombre2<0):
    print("produit positif")
elif nombre1==0 or nombre2 ==0:
    print("null")
else:
    print("négatif")