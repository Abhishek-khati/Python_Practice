l=[7,3,6,7,9,3]
small=l[0]      
for i in l:
    if i<small:
        small=i
    else:
        continue
print(small)        
