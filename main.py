from datetime import datetime
from blinkit_model import Product, User, Address

def make_key(name: str, unit: str) -> tuple :
    return (name.strip().lower(), unit.strip().lower().replace(" ", ""))

def add_Product():
    name = input("Enter the name of the Product: ")
    unit = input("Enter the unit (500ml / 1Kg): ")

    key = make_key(name, unit)
    # product already exists
    if(key in Product.product_ids):
        prod_id = Product.product_ids[key]
        qty = int(input("Enter the quantity of the Product: "))
        Product.product_list[prod_id].quantity += qty
        return
    
    # product doesn't exist (new)
    cp = int(input("Enter cost price (in paise): "))
    mrp = int(input("Enter MRP (in paise): "))
    quantity = int(input("Enter the quantity of the Product: "))
    category = input("Enter Category: ")
    description = input("Enter Description: ")
    P = Product(name, unit, cp, mrp, quantity, category, description)
    Product.product_ids[key] = P.id
    Product.product_list.append(P)

def add_User():
    name = input("Enter your name: ")
    role = input("Enter your role (customer, rider, storeAdmin): ")
    phone_number = input("Enter your phone number: ")
    add = input("Enter your full address: ")
    label = input("Enter a label for this address: ")
    address = Address(label, add)
    U = User(name, role, phone_number, address)
    User.user_ids[name] = U.user_id
    User.user_list.append(U)


def browse_Product():
    print("\n---Products---")
    for product in Product.product_list:
        product.display_product()


def add_to_cart():
    user_name = input("Enter your name: ")
    if user_name not in User.user_ids:
        print('No user with this name')
        return
    user_id = User.user_ids[user_name]
    prod_name = input("Enter the name of the Product you want to buy: ")
    unit = input(f'Enter the unit of {prod_name}: ')
    key = make_key(prod_name, unit)
    if(key not in Product.product_ids):
        print('No Product found with name')
        return
    prod_id = Product.product_ids[key]
    qty = int(input("Enter the quantity of the Product you want to buy: "))
    if qty<=0 : 
        print("Buy again with a valid quantity")
        return
    if Product.product_list[prod_id].quantity < qty : 
        print("Not enough Stock")
        print("Available quantity: ", Product.product_list[prod_id].quantity)
        return

    # add the product to cart
    Product.product_list[prod_id].quantity -= qty
    cart = User.user_list[user_id].cart
    cart[prod_id] = cart.get(prod_id, 0) + qty
    print(f"Bought {Product.product_list[prod_id].name} with quantity {qty}")

def remove_from_cart():
    user_name = input('Enter your name: ')
    if(user_name not in User.user_ids):
        print('No user with this name !')
        return
    user_id = User.user_ids[user_name]
    prod_name = input('Enter the name of the product you want to remove: ')
    unit = input(f'Enter the unit of {prod_name}: ')
    key = make_key(prod_name, unit)
    if key not in Product.product_ids:
        print('No Product found !')
        return
    prod_id = Product.product_ids[key]
    u = User.user_list[user_id]
    cart = u.cart
    if prod_id not in cart:
        print('Product not in cart !')
        return
    qty = int(input('Enter the quantity you want to remove: '))
    if qty <= 0:
        print("Enter valid quantity to remove")
        return
    removed = min(qty, cart[prod_id])
    cart[prod_id] -= removed
    Product.product_list[prod_id].quantity += removed
    if cart[prod_id] == 0: cart.pop(prod_id, None)
    

while(True):
    print("\nEnter")
    print("0 -> Exit")
    print("1 -> Add Product")
    print("2 -> Add User")
    print("3 -> Browse Product")
    print("4 -> Add Product to your Cart")
    print("5 -> Remove Product from your Cart")
    choice = input()
    if(choice == '1') : add_Product()
    elif(choice == '2') : add_User()
    elif(choice == '3') : browse_Product()
    elif(choice == '4') : add_to_cart()
    elif(choice == '5') : remove_from_cart()
    else : 
        print("\nExit Successful\n")
        break

print("\n---Products---")
for product in Product.product_list:
    product.display_product()

print("\n---Users---")
for user in User.user_list:
    user.display_user()