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
