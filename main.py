from datetime import datetime
from blinkit_model import Product, User, Address
# DarkStore, StoreInventory, Order, OrderItem;

def add_User(user_list: list[User]):
    name = input("Enter your name: ")
    role = input("Enter your role (customer, rider, storeAdmin): ")
    phone_number = input("Enter your phone number: ")
    add = input("Enter your full address: ")
    label = input("Enter a label for this address: ")
    address = Address(label, add)
    U = User(name, role, phone_number, address)
    user_list.append(U)


def add_Product(product_list: list[Product]):
    name = input("Enter the name of the Product: ")
    unit = input("Enter the unit (500ml / 1Kg): ")
    cp = float(input("Enter cost price: "))
    mrp = float(input("Enter MRP: "))
    category = input("Enter Category: ")
    description = input("Enter Description: ")
    P = Product(name, unit, cp, mrp, category, description)
    product_list.append(P)

product_list = []
user_list = []

while(True):
    print("\nEnter")
    print("0 -> Exit")
    print("1 -> Add Product")
    print("2 -> Add User")
    choice = int(input())
    if(choice == 1) : add_Product(product_list)
    elif(choice == 2) : add_User(user_list)
    else : 
        print("\nExit Successful\n")
        break

print("\n---Products---")
for product in product_list:
    product.display_product()

print("\n---Users---")
for user in user_list:
    user.display_user(product_list)