import random
n=random.randint(1,3)
colours=["red","blue"]
for i in colours:
    for j in range (1,n+1):
        print(i,end="")
    print()