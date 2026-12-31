def factorielle(n):
    resultat=1
    for i in range(1,n+1):
        resultat=resultat*i
    return resultat
        
print(factorielle(3))

def est_carre_parfait(nombre):
    i = 0

    while i * i <= nombre:
        if i * i == nombre:
            return True
        i = i + 1

    return False


print(est_carre_parfait(16)) 
print(est_carre_parfait(50))  
print(est_carre_parfait(0))   
