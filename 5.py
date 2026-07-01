import numpy as np
#a) 1D array of 10 random numbers between 0 and 1 using np.random.rand()
a=np.random.rand(10)

#b)3x3 matrix of random numbers from standard normal distribution using np.random.randn()
b=np.random.randn(3,3)

#c)A 2D array 4x5 of random intergers between 10 and 50 using np.random.randint()
c=np.random.randint(10,51,[4,5])

print("1D array of 10 random numbers between 0 and 1:",a)
print("\n3x3 matrix of random numbers from standard normal distribution:",b)
print("\n2D array 4x5 of random intergers:",c)