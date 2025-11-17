def root(n):
    if int(n)<10:
        return n
    else:
        sumofnum=sum(int(i)for i in str(n))
        return root(sumofnum)

n=input("enter a number")
de=root(n)
print(de)