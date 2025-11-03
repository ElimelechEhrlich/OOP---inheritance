class Animals:
    def __init__(self):
        pass

    def sound(self):
        return ('sound:')

class Dog(Animals):
    def sound(self):
        return super().sound() + '"Woof"'

class Cat(Animals):
    def sound(self):
        return super().sound() + '"Meow"'


animals = [Dog(),Cat()]
for i in animals:
    print (i.sound())


