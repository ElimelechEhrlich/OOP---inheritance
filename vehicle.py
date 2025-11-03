class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self): #→ prints "The vehicle is moving"
        return ('The vehicle is moving')


class Car(Vehicle):
    def move(self):
        return ('The car drives')


class Plane(Vehicle):
    def move(self):
        return ('The plane flies')



a = Car('BYD', 'Seal')
b = Plane('ATR', 'ATR42')
c = Car('Toyota', 'Corola')
vehicle: Vehicle = [a, b, c]

for i in vehicle:
    print (i.brand, i.model, i.move())

    
