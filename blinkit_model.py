import math
from datetime import date, datetime

# 1. Product Class
class Product:
    count = 0
    product_list = []
    product_ids = {}

    def __init__(
        self,
        name: str,
        unit: str,
        cost_price: int,    # money is taken as paise not rupee (int not float)
        mrp: int,
        quantity: int,
        category: str,
        description: str = ""
        # image_url: str = ""
    ):
        Product.count += 1
        self.id = Product.count-1
        self.name = name
        self.unit = unit                # Package size, e.g., "500 ml", "1 kg"
        self.cost_price = cost_price
        self.mrp = mrp
        self.selling_price = mrp
        self.quantity = quantity
        self.category = category
        self.description = description
        # self.image_url = image_url

    def display_product(self):
        print(f"\n{self.name}\tPrice: {self.selling_price}\n({self.unit})\tCategory: {self.category}\nDescription: {self.description}\nRemaining Quantity: {self.quantity}")


# 2. User Class
class User:
    count = 0
    user_list = []
    user_ids = {}

    def __init__(self, name: str, role: str, phone_number: str, address: "Address" = None):
        User.count += 1
        self.user_id = User.count-1
        self.name = name
        self.role = role
        self.phone_number = phone_number
        self.joined_on = datetime.now()
        self.addresses = [address] if address is not None else []       # List of Address objects
        self.cart = {}                                                  # Maps (product_id: quantity)

    def add_address(self, address: "Address"):                          # NOTE: passing Address Object not string
        self.addresses.append(address)

    def display_prod_of_cart(self, prod_id, qty):
        # for product in product_list:
        #     if(product.id == prod_id):
        #         print(f"Name: {product.name}\tUnit: {product.unit}\tPrice: {product.selling_price}\tQuantity: {qty}\tTotal Price: {product.selling_price*qty}")
        #         return
        print(f"Name: {Product.product_list[prod_id].name}\tUnit: {Product.product_list[prod_id].unit}\tPrice: {Product.product_list[prod_id].selling_price}\tQuantity: {qty}\tTotal Price: {Product.product_list[prod_id].selling_price*qty}")


        
    def display_user(self):
        print(f"\nName: {self.name}\nRole: {self.role}\nPhone Number: {self.phone_number}\nJoined On: {self.joined_on}")
        for add in self.addresses:
            add.display_address()
        print("---Our Cart---")
        for prod_id, qty in self.cart.items():
            self.display_prod_of_cart(prod_id, qty)


# 3. Address Class
class Address:
    # count = 0
    def __init__(self, label: str, full_address: str):
        self.label = label
        self.full_address = full_address

    def display_address(self):
        print(f"Address: {self.label} -> {self.full_address}")