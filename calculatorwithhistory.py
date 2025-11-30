def watch_history():
    with open("history.txt","r")as f:
        data=f.read()
        print(data)
def clear_history():
    with open("history.txt","w")as f:
        f.write("")
    print("history cleared")
while True:
    exp=input("enter your exppression")
    l=exp.split()
    num1,op,num2=l
    num1=float(num1)
    num2=float(num2)

    k=0
    for i in range(len(l)):
   
        if op=="+":
            k=num1+num2
        elif op=="-":
            k=num1-num2
        elif op=="*":
            k=num1*num2
        elif op=="/":
            if num2==0:
                break
            k=num1/num2
    print(f"{exp}={k}")
    with open("history.txt","a")as f:
        f.write(f"{exp}={k}\n")
    i=input("do you want to restart(yes/no)").strip().lower()
    if i=="no":
        break
i=input("do you want to see history(yes/no)").strip().lower()
if i=="yes":
    watch_history()
else:
    pass
j=input("do you want to clear history(yes/no)").strip().lower()
if i=="yes":
    clear_history()
else:
    pass
