import numpy as np
a=np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9] 
])
print(np.sum(a,axis=0))
print(np.sum(a,axis=1))
print(np.max(a,axis=0))
print(np.min(a,axis=1))

b=np.array([1,2,3,4,5,6])
print(b.reshape(3,2))
print(a.ravel())
print(a.flatten())

c=a.flatten()
c[0]=10
print(a)
print(c)

d=a.ravel()
d[0]=10
print(a)
print(d)