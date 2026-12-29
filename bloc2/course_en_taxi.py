Prix=float(input("Prix du compteur: "))
Heure=int(input("Heure(0 a 23): "))
if Heure<0 or Heure>23:
    print("Erreur Heure indisponible")
if Prix <0:
    print("Erreur le prix est negatif")
if Heure>=20:
    print(f"prix a payer: {Prix*1.5:.2f}DH")
elif Heure<6:
    print(f"prix a payer: {Prix*1.5:.2f}DH")
else:
    print(f"prix a payer:{Prix:.2f}DH")