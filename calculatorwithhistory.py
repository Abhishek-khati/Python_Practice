import re
def watch_history():
    with open("history.txt","r")as f:
        data=f.read()
        print(data)
def clear_history():
    with open("history.txt","w")as f:
        f.write("")
    print("history cleared")
while True:
    exp = input("ENTER THE EXPRESSION: ")
    if not re.match("^[0-9+\-*/(). ]+$", exp):
        print("Invalid expression. Please use only numbers and operators (+, -, *, /, (, )).")
        continue    
    try:
        result = eval(exp)
        print("RESULT:", result)
        with open("history.txt", "a") as f:
            f.write(f"{exp} = {result}\n")
    except Exception as e:
        print("Error evaluating expression:", e)

    i = input("Do you want to restart (yes/no): ").strip().lower()
    if i == "no":
        break

i=input("Do you want to watch history(yes/no)").strip().lower()
if i=="yes":
    watch_history()
else:
    pass
j=input("Do you want to clear history(yes/no)").strip().lower()
if j=="yes":
    clear_history()
else:
    pass
    
