"""1_ Le type de 12 est : int(nombre)/le type de "12" est : string(texte)/ le type de
12.5 est: float""" 
print(type("12"))

nombre= input("Donner un nombre: ")
print(nombre*2) # Le nombre s ecrit deux fois et pas son double
a=1
b=2
a,b=b,a
print(a,b)