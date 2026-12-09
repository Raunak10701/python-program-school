import math


number=57
while number>=10:
    localnumber=number//10
    if localnumber%2==0:
        break
    else:
        print(math.factorial(localnumber))


    number=number-5