number=input("enter a number")
if number==number[::-1]:
    print(number," is a Palindrome number")
else:
    print(number," is not a Palindrome number",number)

# Palindrome without reverse or slicing
a=765
b=a
s=" "
while b>0:
    d=b%10
    s+=str(d)
    b=b//10
if a==int(s):
    print("Palindrome") 
else:
    print("not palindrome")
 # user will give you name and marks and you have to store it in the dictionary and then  user will give the name of the user as the inout and then you have to find out the total average if the marks of that user
if __name__== '__main__':
    n = int(input())
    st={}
    for _ in range(n):
        data = input().split()
        name=data[0]
        marks=list(map(float,data[1:])) #ye pehle se list tha toh phit list typecast isliye kiya kyuki map ek map iterator return karta hai
        st[name]=marks
    inp=input()
    if inp in st:
        marks= st[inp]
        avgr=sum(marks)/len(marks)
        print(f"{avgr:.2f}")
    else:
        print("invalid number")  
