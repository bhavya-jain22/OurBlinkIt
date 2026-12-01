import math
from datetime import date, datetime


# 1. Category Class
class Category:
    def __init__(self, category_id: int, name: str, slug: str, image_url: str = ""):
        self.category_id = category_id
        self.name = name
        self.slug = slug                # URL-friendly name, e.g., "dairy-bread"
        self.image_url = image_url


# 2. Product Class
class Product:
    def __init__(
        self,
        product_id: int,
        name: str,
        unit: str,
        mrp: float,
        selling_price: float,
        category: Category,
        description: str,
        image_url: str = ""
    ):
        self.product_id = product_id
        self.name = name
        self.unit = unit                # Package size, e.g., "500 ml", "1 kg"
        self.mrp = mrp
        self.selling_price = selling_price
        self.category = category
        self.description = description
        self.image_url = image_url


# 3. User Class
class User:
    def __init__(self, user_id: int, phone_number: str, name: str, role: str = "customer"):
        self.user_id = user_id
        self.phone_number = phone_number
        self.name = name
        self.role = role                # "customer", "store_manager", "rider", "admin"
        self.created_at = datetime.now()
        self.addresses = []             # List of Address objects belonging to this user
        self.cart = {}                  # Maps (product_id: quantity)

    def add_address(self, address: "Address"):  # NOTE: passing Address Object not string
        self.addresses.append(address)


# 4. Address Class
class Address:
    def __init__(self, address_id: int, user_id: int, label: str, full_address: str, lat: float, lng: float):
        self.address_id = address_id
        self.user_id = user_id
        self.label = label
        self.full_address = full_address
        self.lat = lat
        self.lng = lng


# 5. StoreInventory Class (Physical stock, reservations & expiry inside ONE dark store)
class StoreInventory:
    def __init__(
        self,
        inventory_id: int,
        store_id: int,
        product: Product,
        stock_quantity: int,
        mfg_date: date,
        exp_date: date
    ):
        self.inventory_id = inventory_id
        self.store_id = store_id
        self.product = product
        self.stock_quantity = stock_quantity
        self.reserved_quantity = 0      # Held during active checkout
        self.mfg_date = mfg_date
        self.exp_date = exp_date

    def is_expired(self) -> bool:
        return date.today() > self.exp_date

    def available_stock(self) -> int:
        if self.is_expired():
            return 0
        return self.stock_quantity - self.reserved_quantity


# 6. DarkStore Class (Micro-warehouse serving a 2-3 km radius)
class DarkStore:
    def __init__(
        self,
        store_id: int,
        name: str,
        lat: float,
        lng: float,
        service_radius_km: float = 3.0,
        is_active: bool = True
    ):
        self.store_id = store_id
        self.name = name
        self.lat = lat
        self.lng = lng
        self.service_radius_km = service_radius_km
        self.is_active = is_active
        self.inventory = {}             # Maps (product_id -> StoreInventory object)

    def add_stock(self, inventory_item: StoreInventory):
        self.inventory[inventory_item.product.product_id] = inventory_item

    # We use the Haversine formula instead of Manhattan distance (|x1 - x2| + |y1 - y2|)
    # because our inputs are GPS coordinates (latitude and longitude in degrees) on a curved sphere,
    # not flat grid coordinates in meters or kilometers.
    def distance_to(self, address: Address) -> float:
        R = 6371.0
        d_lat = math.radians(address.lat - self.lat)
        d_lng = math.radians(address.lng - self.lng)
        a = (
            math.sin(d_lat / 2) ** 2
            + math.cos(math.radians(self.lat))
            * math.cos(math.radians(address.lat))
            * math.sin(d_lng / 2) ** 2
        )
        return round(R * (2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))), 2)

    def get_catalog(self, category_slug: str = None, search: str = None) -> list:
        results = []
        for item in self.inventory.values():
            if item.available_stock() <= 0:
                continue
            if category_slug and item.product.category.slug != category_slug:
                continue
            if search and search.lower() not in item.product.name.lower():
                continue
            results.append(item)
        return results


# 7. OrderItem Class (Freezes quantity & price at purchase time)
class OrderItem:
    def __init__(self, order_item_id: int, order_id: int, product: Product, quantity: int, price_at_purchase: float):
        self.order_item_id = order_item_id
        self.order_id = order_id
        self.product = product
        self.quantity = quantity
        self.price_at_purchase = price_at_purchase

    def subtotal(self) -> float:
        return self.quantity * self.price_at_purchase


# 8. Order Class (Tracks order lifecycle & derived total_amount)
class Order:
    def __init__(
        self,
        order_id: int,
        user: User,
        store: DarkStore,
        delivery_address: Address,
        items: list,
        delivery_fee: float = 0.0,
        discount: float = 0.0
    ):
        self.order_id = order_id
        self.user = user
        self.store = store
        self.delivery_address = delivery_address
        self.rider = None               # Assigned when a rider accepts delivery
        self.status = "placed"          # placed -> packing -> out_for_delivery -> delivered -> cancelled
        self.items = items
        self.delivery_fee = delivery_fee
        self.discount = discount

        # Derived
        items_total = sum(item.subtotal() for item in items)
        self.total_amount = round(items_total + delivery_fee - discount, 2)
        self.created_at = datetime.now()

    def assign_rider(self, rider: User):
        if rider.role != "rider":
            raise ValueError("Assigned user must have role 'rider'")
        self.rider = rider
        self.status = "out_for_delivery"

    def mark_delivered(self):
        self.status = "delivered"