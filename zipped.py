subject1=[89,90,78,93,80]
subject2=[90,91,85,88,86]
subject3=[91,92,83,89,90.5]
c=list(zip(subject1,subject2,subject3))

ans=[]
for i in c:
    s=0
    for j in i :
        s+=j
    ans.append(round(s/len(i),1))
for i in ans:
    print(i)
