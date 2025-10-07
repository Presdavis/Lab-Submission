cafeName = "Campus Cafe!"
taxRate = 0.07
discountCode = "STUDENT10"
discountUsed = False

# Cart Lists 
# These hold the items added to the cart (NEEDS FIXED)
names, prices, quantities = [], [], []

#  Menu Items
# Predefined food and drink options
foods, foodPrices = ["Sandwich", "Cake"], [5.00, 3.00]
drinks, drinkPrices = ["Coffee", "Tea"], [2.50, 2.00]

# Show welcome banner with café name and tax rate
def show_Banner():
    print("Welcome to", cafeName)
    print("Tax rate: 7%")
#Youtube tutorial gave me to cafename idea prob pointless

# Add item to cart if valid
def add_Item(name, price, qty):
    if name and price > 0 and qty > 0:
        names.append(name)
        prices.append(price)
        quantities.append(qty)
        print("Added", qty, name)

# Display cart contents, subtotal, average, and most expensive item
def view_Cart():
    if not names:
        print("Cart is empty.")
        return
    total = 0
    for i in range(len(names)):
        line = prices[i] * quantities[i]
        total += line
        print(f"{i+1}. {names[i]} - {quantities[i]} x {prices[i]} = {round(line,2)}")
    print("Subtotal:", round(total,2))
    print("Average line total:", round(total/len(names),2))
    maxPrice = max(prices)
    print("Most expensive item:", names[prices.index(maxPrice)], "at", maxPrice)

# Remove item from cart by number
def remove_Item():
    num = int(input("Item number to remove: "))
    if 1 <= num <= len(names):
        names.pop(num-1)
        prices.pop(num-1)
        quantities.pop(num-1)

# Checkout: apply discount, calculate tax, show receipt
def checkout():
    global discountUsed
    print("\nThanks for ordering from", cafeName)
    if not names:
        print("Cart is empty.")
        return
    sub = sum(prices[i]*quantities[i] for i in range(len(names)))
    code = input("Enter discount code: ")
    discount = sub*0.10 if code==discountCode and not discountUsed else 0
    if discount: discountUsed = True
    tax = (sub - discount) * taxRate
    total = sub - discount + tax
    view_Cart()
    print("Discount:", round(discount,2))
    print("Tax:", round(tax,2))
    print("Total:", round(total,2))
    exit()

# Show menu for food or drinks and let user add items
def show_Menu(items, itemPrices):
    for i in range(len(items)):
        print(f"{i+1}. {items[i]} - ${itemPrices[i]}")
    choice = int(input("Choose item: "))
    if 1 <= choice <= len(items):
        qty = int(input("Quantity: "))
        add_Item(items[choice-1], itemPrices[choice-1], qty)

# Submenu to choose between food and drinks
def order_Menu():
    while True:
        print("\n1. Food\n2. Drinks\n3. Back")
        pick = input("Choose: ")
        if pick == "1":
            show_Menu(foods, foodPrices)
        elif pick == "2":
            show_Menu(drinks, drinkPrices)
        elif pick == "3":
            break

# Main menu loop
def main_Menu():
    show_Banner()
    while True:
        print("\nMain Menu\n1. Order Items\n2. View Cart\n3. Remove Item\n4. Checkout\n5. Quit")
        choice = input("Pick: ")
        if choice == "1":
            order_Menu()
        elif choice == "2":
            view_Cart()
        elif choice == "3":
            view_Cart()
            remove_Item()
        elif choice == "4":
            checkout()
        elif choice == "5":
            print("Please come again and have a wonderful day")
            break


main_Menu()

#Praise heavens I can sleep if you see this I have been troubleshooting and watching youtube for like 7 hours if I dont make it to class im dead
#finish time 1:22Am

