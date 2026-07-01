import numpy as np
#create a 1D array of 20 intergers between 1 and 50
a=np.random.randint(1,50,20)
print("1D array of 20 intergers between 1 and 50:",a)
#Reshape it into 4x5 matrix
b=a.reshape(4,5)
print("Reshape into 4x5 matrix:",b)
#print sum,mean and standard deviation
print("Sum:",b.sum())
print("Mean:",b.mean())
print("Standard Deviation:",b.std())
#find maximun value in each row 
print("Maximum value in each row:",b.max(axis=1))



