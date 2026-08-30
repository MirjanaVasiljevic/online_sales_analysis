from product_manager import ProductManager
from product import Product
manager = ProductManager()

product1 = Product(name="Laptop", price=800, quantity=12)
product2 = Product(name="Charger", price=75, quantity=13)
product3 = Product(name="Mouse", price=45, quantity=20)

manager.new_product(product1)
manager.new_product(product2)
manager.new_product(product3)
manager.display_products()
print(f"Total inventory value: {manager.total_value()}")
manager.remove_product("Charger")
manager.display_products()

