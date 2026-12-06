from product_manager import ProductManager
from product import Product
from cart import Cart

manager = ProductManager()

product1 = Product(name="Laptop", price=800, quantity=17)
product2 = Product(name="Charger", price=75, quantity=13)
product3 = Product(name="Mouse", price=45, quantity=18)
product4 = Product(name="Apple watch", price=120, quantity=8)
product5 = Product(name="iPhone 17", price= 1200, quantity= 11)
product6 = Product(name="iPad", price= 960, quantity= 7)
product7 = Product(name="phone case", price= 8, quantity=23)



manager.new_product(product1)
manager.new_product(product2)
manager.new_product(product3)
manager.remove_product("Charger")
manager.display_products()
print(f"Total inventory value: {manager.total_value()}")

cart = Cart()
cart.add_product(product2)
cart.add_product(product4)
cart.add_product(product5)

cart.display_cart()
    
print(f"Total cart value: {cart.total_cart_value()}")


