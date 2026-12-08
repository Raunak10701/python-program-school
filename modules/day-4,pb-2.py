import random
n=random.randint(2,3)
numbers=[10,20,30]
for i in numbers:
    for j in range (1,n):
        print(i+j,end="")
    print()
