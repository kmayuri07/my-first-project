class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def show_brand(self):
        print("Brand:", self.brand)


class Car(Vehicle):
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        pass

    def show_model(self):
        print("model: ",self.model)
        pass


car1 = Car("Toyota", "Fortuner")

car1.show_brand()
car1.show_model()