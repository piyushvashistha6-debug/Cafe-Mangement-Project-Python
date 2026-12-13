#define the menu of the restaurant 
menu = {'Pizza': 100,
'Pasta':80, 
'Burger':40,
'Salad':120,
'Coffee':30,
}

#greet 
print("Welcome to Hungry Food Point ")
print("Pizza: Rs40\nPasta: Rs80\nSalad: Rs120\nCoffee: Rs30\nBurger: Rs40")
order_total = 0

item_1 = input("Enter the name of the item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1]
    print(f"Your item {item_1} has been added to your order")
else: 
    print(f"Ordered item {item_1} is not available yet!")

another_order = input("Do you want to add another item? (Yes/No)")
if another_order == "Yes" or "yes": 
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu: 
        order_total += menu[item_2]
        print(f"Item {item_2} has been added to order")

    else:
        print(f"Ordered item {item_2} is not available!")

print(f"The total amount of items to pay is {order_total}")