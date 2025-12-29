import numpy as np
x=np.array([[10,20],[30,40]])
y=x[:,1]
print(y)
y[1]=999
print(x)# by this exampple we understand that slicing in python also gives us view not a copy
