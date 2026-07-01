import numpy as np
#create a 4x4 matrix of random integers between 1 and 100
a=np.random.randint(1,100,(4,4))
print(a)
print("Shape:",a.shape)
print("Dimensions:",a.ndim)
print("Size:",a.size)
print("Data type:",a.dtype)
print("Minimum:",a.min())
print("Maximum:",a.max())