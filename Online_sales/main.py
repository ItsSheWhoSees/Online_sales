from product import Product
from product_manager import ProductManager

pm = ProductManager()

pm.add_product(Product("Laptop", 85000, 5))
pm.add_product(Product("Telefon", 45000, 10))
pm.add_product(Product("Miš", 1500, 25))
pm.add_product(Product("Tastatura", 3500, 15))

pm.show_products()
pm.total_value()

pm.remove_product()
pm.show_products()
