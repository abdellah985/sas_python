""" n=1 --> total=1/n=2--> total=3/n==3--> total=6 """
#1
total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total)
#2
"""n = 1
while n <= 3:
    print("n à la sortie :", n) 
     #1 se repette plusieurs fois car la condition 1 est vrai donc il ya rien pour la stoper
    """
#3
for n in range(1,11):
    if n==4:
        continue
    if n==8:
        break
    print(n) #1/2/3/5/6/7
#4
while True:
    mot = input("Donner un mot: ")
    if mot == "stop":
        break

    
    