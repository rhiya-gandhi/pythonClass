import protype
import asyncio

class product:
    def __init__(self,proid,pname,price,stock):
        self.proid = proid
        self.pname = pname
        self.price = price
        self.__stock = stock
    def display (self):
        print("product id: ", self.proid)
        print("product name ", self.pname)
        print("product price ", self.price)
        print("product stock ", self.get_stock())
        print("product type ", protype.product_type(self.price))

    def get_stock(self):
        return self.__stock
    def set_stock(self,stock):
        if stock > 0:
            self.__stock = stock
        else:
            print("invalid stock")

    def product_type(self):
        return protype.product_type(self.price)

    def __add__(self,other):
        return self.price + other.price
    
        
# A static method does not require self or cls.
# It works independently of individual object data.
    @staticmethod
    def calculate_discount(price):
        discounted_price = price - (price * 0.20)
        print("20 percent discount on product is : ", discounted_price)

class shoppoing_cart: 
    def __init__(self):
        self.cart = []

    def add_pro(self,product):
        self.cart.append(product)

    def display_cart(self):
        for p in self.cart:
            p.display()

p1= product(1,"soap",200,20)
p2= product(2,"shampoo",600,30)
p1.display()
p1.set_stock(30)
print("modified stock ", p1.get_stock())
p1.calculate_discount(p1.price)
s1 = shoppoing_cart()
s1.add_pro(p1)
s1.display_cart()
print(p1+p2)