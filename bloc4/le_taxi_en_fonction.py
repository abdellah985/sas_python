def prix_course(prix,Heure):
    if Heure <0:
        return "Heure est negative"
    if Heure>=20:
        return prix*1.5
    elif Heure<6:
        return prix*1.5
    else:
        return prix
    
    
print(prix_course(10,5))
assert prix_course(10,19)==10
assert prix_course(10,20)==15.0
assert prix_course(10,5)==15.0
    
