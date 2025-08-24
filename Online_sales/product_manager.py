from product import Product

class ProductManager:
    def __init__(self):
        self.products = []
    
    def add_product(self, product:Product):
        """Adding new products"""
        self.products.append (product)

    def show_products (self):
        """Showing all products"""
        if not self.products:
            print("No products to show")
        else: 
            print("List of all products")
            for product in self.products: 
                product.show_product_info()
                
    def total_value(self):
        """Showing all products: price * quantity"""
        total = 0
        for product in self.products:
            product_value =  product.price * product.quantity 
            total += product_value
            print(f"Total value  {product.name}: {product_value} RSD")
        print("Total for all: ", total)    
        return total
    
    def remove_product(self):
        n = input ("Unesite proizvod koji hocete da izbacite iz inventara: ")
        for product in self.products:
            if product.name == n:
                self.products.remove(product)
                print(f"Proizvod {n} je uklonjen iz inventara")
                return
            else:
                print(f"Proizvod {n} nije pronadjen u inventaru")

                
