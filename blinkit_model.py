import math
from datetime import date, datetime

# 1. Product Class
class Product:
    count = 0
    def __init__(
        self,
        name: str,
        unit: str,
        cost_price: float,
        mrp: float,
        category: str,
        description: str = "",
        # image_url: str = ""
    ):
        Product.count += 1
        self.id = Product.count
        self.name = name
        self.unit = unit                # Package size, e.g., "500 ml", "1 kg"
        self.cost_price = cost_price
        self.mrp = mrp
        self.selling_price = mrp
        self.category = category
        self.description = description
        # self.image_url = image_url

    def display_product(self):
        print(f"\n{self.name}\tPrice: {self.selling_price}\n({self.unit})\tCategory: {self.category}\nDescription: {self.description}")


# 2. User Class
class User:
    count = 0
    def __init__(self, name: str, role: str, phone_number: str, address: "Address" = None):
        User.count += 1
        self.user_id = User.count
        self.name = name
        self.role = role
        self.phone_number = phone_number
        self.joined_on = datetime.now()
        self.addresses = [address] if address is not None else []       # List of Address objects
        self.cart = {}                                                  # Maps (product_id: quantity)

    def add_address(self, address: "Address"):                          # NOTE: passing Address Object not string
        self.addresses.append(address)

    def display_prod_of_cart(self, prod_id, product_list, qty):
        # for product in product_list:
        #     if(product.id == prod_id):
        #         print(f"Name: {product.name}\tUnit: {product.unit}\tPrice: {product.selling_price}\tQuantity: {qty}\tTotal Price: {product.selling_price*qty}")
        #         return
        print(f"Name: {product_list[prod_id].name}\tUnit: {product_list[prod_id].unit}\tPrice: {product_list[prod_id].selling_price}\tQuantity: {qty}\tTotal Price: {product_list[prod_id].selling_price*qty}")


        
    def display_user(self, product_list):
        print(f"\nName: {self.name}\nRole: {self.role}\nPhone Number: {self.phone_number}\nJoined On: {self.joined_on}")
        for add in self.addresses:
            add.display_address()
        print("---Our Cart---")
        for prod_id, qty in self.cart.items():
            self.display_prod_of_cart(prod_id-1, product_list, qty)


# 3. Address Class
class Address:
    # count = 0
    def __init__(self, label: str, full_address: str):
        self.label = label
        self.full_address = full_address

    def display_address(self):
        print(f"Address: {self.label} -> {self.full_address}")


# # 4. StoreInventory Class (Physical stock, reservations & expiry inside ONE dark store)
# class StoreInventory:
#     count = 0
#     def __init__(
#         self,
#         inventory_id: int,
#         store_id: int,
#         product_id: int,
#         stock_quantity: int,
#         mfg_date: date,
#         exp_date: date
#     ):
#         self.inventory_id = inventory_id
#         self.store_id = store_id
#         self.product = product_id
#         self.stock_quantity = stock_quantity
#         self.mfg_date = mfg_date
#         self.exp_date = exp_date

#     def is_expired(self) -> bool:
#         return date.today() > self.exp_date

#     def available_stock(self) -> int:
#         if self.is_expired():
#             return 0
#         return self.stock_quantity - self.reserved_quantity


# # 5. DarkStore Class (Micro-warehouse serving a 2-3 km radius)
# class DarkStore:
#     dark_store_count = 0
#     def __init__(
#         self,
#         store_id: int,
#         name: str,
#         lat: float,
#         lng: float,
#         service_radius_km: float = 3.0,
#         is_active: bool = True
#     ):
#         self.store_id = store_id
#         self.name = name
#         self.lat = lat
#         self.lng = lng
#         self.service_radius_km = service_radius_km
#         self.is_active = is_active
#         self.inventory = {}             # Maps (product_id -> StoreInventory object)

#     def add_stock(self, inventory_item: StoreInventory):
#         self.inventory[inventory_item.product.product_id] = inventory_item

#     # We use the Haversine formula instead of Manhattan distance (|x1 - x2| + |y1 - y2|)
#     # because our inputs are GPS coordinates (latitude and longitude in degrees) on a curved sphere,
#     # not flat grid coordinates in meters or kilometers.
#     def distance_to(self, address: Address) -> float:
#         R = 6371.0
#         d_lat = math.radians(address.lat - self.lat)
#         d_lng = math.radians(address.lng - self.lng)
#         a = (
#             math.sin(d_lat / 2) ** 2
#             + math.cos(math.radians(self.lat))
#             * math.cos(math.radians(address.lat))
#             * math.sin(d_lng / 2) ** 2
#         )
#         return round(R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))), 2)

#     def get_catalog(self, category_slug: str = None, search: str = None) -> list:
#         results = []
#         for item in self.inventory.values():
#             if item.available_stock() <= 0:
#                 continue
#             if category_slug and item.product.category.slug != category_slug:
#                 continue
#             if search and search.lower() not in item.product.name.lower():
#                 continue
#             results.append(item)
#         return results


# # 6. OrderItem Class (Freezes quantity & price at purchase time)
# class OrderItem:
#     order_item_count = 0
#     def __init__(self, order_item_id: int, order_id: int, product: Product, quantity: int, price_at_purchase: float):
#         self.order_item_id = order_item_id
#         self.order_id = order_id
#         self.product = product
#         self.quantity = quantity
#         self.price_at_purchase = price_at_purchase

#     def subtotal(self) -> float:
#         return self.quantity * self.price_at_purchase


# # 7. Order Class (Tracks order lifecycle & derived total_amount)
# class Order:
#     order_count = 0
#     def __init__(
#         self,
#         order_id: int,
#         user: User,
#         store: DarkStore,
#         delivery_address: Address,
#         items: list,
#         delivery_fee: float = 0.0,
#         discount: float = 0.0
#     ):
#         self.order_id = order_id
#         self.user = user
#         self.store = store
#         self.delivery_address = delivery_address
#         self.rider = None               # Assigned when a rider accepts delivery
#         self.status = "placed"          # placed -> packing -> out_for_delivery -> delivered -> cancelled
#         self.items = items
#         self.delivery_fee = delivery_fee
#         self.discount = discount

#         # Derived
#         items_total = sum(item.subtotal() for item in items)
#         self.total_amount = round(items_total + delivery_fee - discount, 2)
#         self.created_at = datetime.now()

#     def assign_rider(self, rider: User):
#         if rider.role != "rider":
#             raise ValueError("Assigned user must have role 'rider'")
#         self.rider = rider
#         self.status = "out_for_delivery"

#     def mark_delivered(self):
#         self.status = "delivered"