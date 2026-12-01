            #MODULES

#RANDOM

#1) randrange() - returns a random number between the given range.
#2) randint() - returns a random integer between the given range.
#3) random() - returns a random float number between 0 and 1.

import math
import random


random.seed(10) #seed() - initializes the random number generator. It can be used to produce the same sequence of random numbers for testing purposes.


print(random.randrange(1,100)) #returns a random number between 1 and 100
print(random.randint(1,200)) #returns a random integer between 1 and 200
print(random.random()) #returns a random float number between 0 and 1






#MATH

#1) pow() - returns the value of x to the power of y.
#2) sqrt() - returns the square root of a number.
#3) math.pow() - returns the value of x to the power of y.
#4) math.sqrt() - returns the square root of a number.
#5) math.ceil() - returns the smallest integer greater than or equal to a number.
#6) math.floor() - returns the largest integer less than or equal to a number.

import math


print(math.pow(2, 3)) #returns the value of 2 to the power of 3
print(math.sqrt(16)) #returns the square root of 16
print(math.ceil(5.3)) #returns the smallest integer greater than or equal to 5.3
print(math.floor(5.3)) #returns the largest integer less than or equal to 5.3