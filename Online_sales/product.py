class Product:
    def __init__(self, name:str, price:int, quantity:int):
        self.name = name
        self.price = price
        self.quantity = quantity 
    
    def show_product_info(self):
        print(f"Naziv: {self.name}")
        print(f"Cena: {self.price} RSD")
        print(f"Količina: {self.quantity}")
        
    
    def update_product_quantity (self):
        try:
            new_quantity =  input("Unesi novu kolicinu: ")
            new_quantity = int(new_quantity)
            if new_quantity <0:
                print("Morate uneti kolicinu vecu od nule")
            else:
                self.quantity = new_quantity
                print("Update quantity:", new_quantity)
        except ValueError:
            print("Morate uneti ceo broj kao kolicinu. Pokusajte ponovo")
