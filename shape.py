from abc import ABC, abstractmethod

class Shape:
    def __init__(self):
        pass
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
    

class circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return self.radius * 3.14  * 2
