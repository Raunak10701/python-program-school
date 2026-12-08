import random

n=random.randint(2,3)
numbers=[2,4,6]
for i in numbers:
    for j in range (0,n):
        print(i,end="")
    print()
