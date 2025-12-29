import numpy as np 
arrar=np.array([1,2,3,4,5,6,7,8,9,10])
print(np.sum(arrar))
print(np.mean(arrar))
print(np.max(arrar))

ar=np.array([[1,2,3],
             [4,5,6]])
print(ar*5)
print(arrar[:5])#print all elements till 5
print(ar[:2]) #print two rows and all columns
print(ar[:2,:1])#print two rows and one column
print(ar[:,:2])#print all rows and one column

a=np.array([[1,2,3],[4,5,6],[7,8,9]])
print(a[:2])  # print all of 2nd row
print(a[:,:1])# print elements of first column
#print(np.sum(a[:5])) python mei directly 2d ements ka sum nhi hot apahle 1 bana padega phir first first five ka sum iske kiye .flatten ka use karn apadega
d=a.flatten()
print(d)# 2d array converted into 1 d array

print(sum(d[:5]))# sum of first 5 elemnts of the array
