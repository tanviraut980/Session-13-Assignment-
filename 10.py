
import numpy as np
try:
 num=int(input("Enter How many numbers you want to generate:"))
 a=np.random.randint(10,100,num)
 print("\n1D Array:",a)
 #print sum,mean and standard deviation
 print("\nMean:",a.mean())
 print("\nMedian:",np.median(a))
 print("\nStandard Deviation:",a.std())
 #print minimum and maximum
 print("\nMinimun:",a.min())
 print("\nMaximum:",a.max())
 #reshape (if possible)
 if num%2==0:
  b=a.reshape(2,num//2)
  print("\nReshape into 2D:")
  print(b)
  print("\nRow-wise sum:",b.sum(axis=1))
 else:
  print("cannot reshape into 2D array")
except ValueError:
 print("Please enter valid number")