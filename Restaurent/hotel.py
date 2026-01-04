menu = {
    'Pizza' : 100, 
    'Pasta' : 50,
    'Burger' : 100,
    'Milk_tea' : 30,
    'Coffee' : 45,
}
print("Welcome to Haleshi Restaurant")
print(" Pizza: Rs100\n Pasta: Rs50\n Burger: Rs100\n Milk_tea: Rs20\n Coffee: 45\n")

order_total = 0
while True:
    
    item_1 = input("Enter the name of item you want to order ( or 'q' for quit): ")

    if item_1 =="q":
        break
    elif item_1 in menu:
         order_total += menu[item_1] 
        
         print(f"Your item {item_1} has been added to your order")     
    else:
        print(f"Sorry, {item_1} is not available.")

    another_order = input("Do you want to add another order?   (Yes/No)")
    if another_order == "No":
            print("Okey, finishing your order...")
            break
    # else:
    #     print("Okey, finishing your order...")   
    #     break


print(f"The total amount of items to pay is Rs{order_total}")    

