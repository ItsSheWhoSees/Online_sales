from product import Product
from product_manager import ProductManager

pm = ProductManager()

pm.add_product(Product("Latop", 85000, 5))
pm.add_product(Product("Telefon", 45000, 10))
pm.add_product(Product("Mis", 1500, 25))
pm.add_product(Product("Tastatura", 3500, 12))


pm.remove_product()
pm.show_products()
