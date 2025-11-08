l1=[4,5,9,7,1,4]
l2=[6,8,9,6,4]
l=[]
for i in l1:
    if i in l2:
        l.append(i)
print("Duplicate elements are:",l)
