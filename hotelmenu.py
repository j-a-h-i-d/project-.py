manu={
    "Pizza":40,
    "Pasta":450,
    "Burger":90,
    "Salad":70,
    "Coffee":50,
}
print("Welcom to Bismila Restaurant")
print("Pizza:40 Tk\nPasta:450 Tk\nBurger:90 Tk\nSalad:70 Tk\nCoffee:50 Tk")
order_total=0
another_order = "yes"
while True:
    item_1 = input("Enter the name of item you want to order=")
    if item_1 in manu:
        order_total = order_total + manu[item_1]
        print(f"Your item {item_1} has been added to your order")
    else:
        print(f"Sorry \U0001F614 sir & mam, Ordered item {item_1} is not available yet!")
    
    another_order = input ("Do you want to add another item? (Yes/No):")
    # if another_order == "Yes":
        # item =input("Enter the name of item = ")
        # if item in manu:
            # order_total += manu[item]
            # print(f" Item {item} has been added to your order")
        # else:
            #  print(f"Sorry \U0001F614 sir & mam, Ordered item {item} is not available yet!")
    # else:
    if another_order == "No":
       break
print(f"The total amount of items to pay is {order_total}")