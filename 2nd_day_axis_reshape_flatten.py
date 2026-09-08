import numpy as np
a=np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9] 
])
print(np.sum(a,axis=0)) # using axis 0 we do calculations columns and using axis 1 we do calculations in row
print(np.sum(a,axis=1))
print(np.max(a,axis=0))
print(np.min(a,axis=1))

b=np.array([1,2,3,4,5,6])
print(b.reshape(3,2))
print(a.ravel())
print(a.flatten())

c=a.flatten()#give a copyof the original one and doesnt change the original while hcnaing the chnges inth  eanother one
c[0]=10
print(a)
print(c)

d=a.ravel()# gives a view of the originaal and change th eoriginal one  if change anything in the not original one  opsite of flatten but both have same work  it is less memory take and fast and oppite id of flatten
d[0]=10
print(a)

print(d)
