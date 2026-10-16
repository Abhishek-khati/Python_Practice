user=int(input("enter days"))
l=[]
for i in range(user):
    temp=float(input("enter temp"))
    l.append(temp)
print(sum(l)/user)

