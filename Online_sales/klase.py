import product
import product_manager
from product import Product

class Cart: 
    def __init__(self):
        self.cart_items =[]

    def add_to_cart(self, product:Product):
            self.cart_items.append(product)
            print(f"Proizvod{product.name} added to the cart")
        
    def show_cart (self):
        for item in self.cart_items:
            print(f"Product: {item.name}, Price: {item.price}, Quantity: {item.quantity}")

    def total_cart_value (self):
        total = sum(item.price * item.quantity for item in self.cart_items)
        print(f"Total cart value is {total} RSD")
        print("Total value is", total)
        return total
        

    


