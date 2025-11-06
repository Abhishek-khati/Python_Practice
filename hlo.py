decimal=int(input("Enter a decimal number: "))
list1=[]
for i in range(100):
    binary=decimal%2
    list1.append(binary)
    decimal=decimal//2
    if decimal==0:
        break   
list1.reverse()
print("The binary equivalent is: ",end="")  
for j in list1:
    print(j,end="")     
    