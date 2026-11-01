from average import average
user=int(input("enter days"))   
l=[]
for i in range(user):
    temp=float(input("enter temp"))
    l.append(temp)  
print(f"Average temp is{average(l):.2f}")
if average(l) > 25:
    print("hot")
else:
    print("cold")

