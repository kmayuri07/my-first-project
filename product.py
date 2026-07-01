class Product:

    def __init__(self, name, price):
        self.name= name
        self.price= price
        pass

    def display_product(self):
        print("name",self.name)
        print("price",int(self.price))
        pass


class Mobile(Product):

    def __init__(self, name, price, brand):
        self.name= name
        self.price= price
        self.brand= brand
        pass

    def display_mobile(self):
        print("name",self.name)
        print("price",int(self.price))
        print("brand",self.brand)
        pass


m1 = Mobile("iPhone", 70000, "Apple")

m1.display_product()
m1.display_mobile()