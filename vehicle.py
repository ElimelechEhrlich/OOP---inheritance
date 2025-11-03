class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self): #→ prints "The vehicle is moving"
        print ('The vehicle is moving')


class Car(Vehicle):
    def move(self):
        print ('The car drives')


class Plane(Vehicle):
    def move(self):
        print ('The plane flies')



a = Car('Toyota', 'Corola')
print (a.brand)
print (a.model)
a.move()
