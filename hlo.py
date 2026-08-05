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

#counting spaces and characters in the string
s="hello world i am abhishek"
count=0
charac=0
for i in range (len(s)):
    if s[i]=="":
        count+=1
    else:
        charac+=1
print(charac)
print(count)

# reverse without slicing
s = "hello world i am abhishek"
t=" "
for i in range(len(s),0,-1):
    t+=s[i-1]
print(t)

# finding the occurence of the substring in a string
def count_substring(string, sub_string):
    c=0
    for i in range(len(string)):
        if string[i:i+len(sub_string)]==sub_string:
            c+=1
    return c 

if __name__ == '__main__':
    string = input().strip()
    sub_string = input().strip()
    
    count = count_substring(string, sub_string)
    print(count)
