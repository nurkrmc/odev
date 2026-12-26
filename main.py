class Shape:
    def __init__(self, width, height):
        self.width = width
        self.height = height
class Rectangle(Shape):
    def calculate_area(self):
        return self.width * self.height
class Square(Shape):
    def calculate_area(self):
        return self.width * self.height
rectangle = Rectangle(10, 5)
square = Square(6, 6)
print("Rectangle area:", rectangle.calculate_area())
print("Square area:", square.calculate_area())
