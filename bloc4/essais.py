#1
  # a vaut None car une fonction avec print affiche None , on doit utiliser return
#2
def double(x):
    return x * 2

assert double(0) == 2 #AssertionError
assert double(4) == 8
assert double(-1) == -2
print("tout va bien")

#3
note=float(input("Donner la note: "))
def mention(note):
    if note>=16:
      return "Très bien"
    elif note>=14:
       return "Bien"
    elif note>=12:
        return "Assez bien"
    elif note>=10:
        return "Passable"
    elif note<10:
        return "Non admis"
    if note<0 or note>20:
        return "Note invalide"
    
    
print(mention(note))

    
    
       

    