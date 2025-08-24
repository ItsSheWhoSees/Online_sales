from product import Product
from product_manager import ProductManager
from klase import Cart

pm = ProductManager()

pm.add_product(Product("Latop", 85000, 5))
pm.add_product(Product("Telefon", 45000, 10))
pm.add_product(Product("Mis", 1500, 25))
pm.add_product(Product("Tastatura", 3500, 12))


pm.remove_product()
pm.show_products()

my_cart = Cart()
my_cart.add_to_cart(pm.products[0])  
my_cart.add_to_cart(pm.products[1])  
my_cart.add_to_cart(pm.products[2])  
my_cart.show_cart()
my_cart.total_cart_value()


