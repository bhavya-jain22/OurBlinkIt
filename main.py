import datetime

class Product:
    def __init__(self, product_id: int, name: str, unit: str, mrp: float, selling_price: float, category: Category, description: str, image_url: str = ""):
        self.product_id = product_id
        self.name = name
        self.unit = unit                    # Package size, e.g., "500 ml", "1 kg"
        self.mrp = mrp
        self.selling_price = selling_price
        self.category = category
        self.description = description

class Category:
    def __init__(self, category_id: int, name: str, image_url: str = ""):
        self.category_id = category_id
        self.name = name
        self.image_url = image_url

class User:
    def __init__(self, user_id: int, phone_number: str, name: str, role: str = "customer"):
        self.user_id = user_id
        self.phone_number = phone_number
        self.name = name
        self.role = role  # "customer", "store_manager", "rider", "admin"
        self.created_at = datetime.now()
        self.addresses = []  # List of Address objects belonging to this user
        self.cart = {}       # Maps (product_id -> quantity)

    def add_address(self, address: "Address"):    # NOTE: passing Address Object not string
        self.addresses.append(address)

class Address:
    def __init__(self, address_id: int, user_id: int, label: str, full_address: str, lat: float, lng: float):
        self.address_id = address_id
        self.user_id = user_id
        self.label = label
        self.full_address = full_address
        self.lat = lat
        self.lng = lng

