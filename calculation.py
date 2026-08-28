class AddTwoNumbers:

    def add(self, a, b):
        return a + b

class AddMultipleNumbers:

    def add(self, *args):
        total = 0

        for number in args:
            total += number

        return total

class Rectangle:

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth

    def perimeter(self):
        return 2 * (self.length + self.breadth)

    def __str__(self):
        return f"Rectangle(length={self.length}, breadth={self.breadth})"

    def __add__(self, other):
        if isinstance(other, Rectangle):
            return self.area() + other.area()

        return NotImplemented



class Square(Rectangle):

    def __init__(self, side):
        super().__init__(side, side)

    def __str__(self):
        return f"Square(side={self.length})"