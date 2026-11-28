from typing import List
class Product:
    def __init__(self,name : str,price : int):
        self.name = name
        self.price = price
    def get_name(self):
        return self.name
    def get_price(self):
        return self.price

class Cart:
    def __init__(self):
        self.cart : List[Product] = []

    def add_product(self,item : Product):
        self.cart.append(item)
        print(item.get_name())
        print(item.get_price())


item_one = Product('cake',10)

cart = Cart()
cart.add_product(item_one)