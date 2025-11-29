menu={
'Pizza':100,
'Coffee':70,
'Salad':60,
'Sandwich':75,
'Pasta':50,

}
print("=====WELCOME TO OUR RESTAURANT=====")
total_order=0
while True:
    print("This is our menu:\nPizza : 100\nCoffee : 70\nSalad : 60\nSandwich : 75\nPasta : 50")
    item=input("enter your choice").strip()
    if item in menu:
        print("Your order is placed")
        total_order+=menu[item]
    a=input("you want another item (yes/no)").strip().lower()
    if a=="no":
        break
print(f"Your total order is {total_order}\n THANKS FOR VISTING OUR RESTAURANT")