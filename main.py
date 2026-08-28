from calculation import Rectangle, Square
from calculation import add_two_numbers, add


print("===== Q1: Adding Two Numbers =====")

print("10 + 20 =", add_two_numbers(10, 20))


print("\n===== Q2: Adding Multiple Numbers =====")

print("10 + 20 + 30 + 40 =", add(10, 20, 30, 40))


print("\n===== Q3: Rectangle =====")

rectangle1 = Rectangle(10, 5)
rectangle2 = Rectangle(6, 4)

print("Rectangle 1:", rectangle1)
print("Area:", rectangle1.area())
print("Perimeter:", rectangle1.perimeter())

print("\nRectangle 2:", rectangle2)
print("Area:", rectangle2.area())
print("Perimeter:", rectangle2.perimeter())

print("\nCombined Area:")
print(rectangle1 + rectangle2)


print("\n===== Q4: Square =====")

square1 = Square(5)
square2 = Square(4)

print("Square 1:", square1)
print("Area:", square1.area())
print("Perimeter:", square1.perimeter())

print("\nSquare 2:", square2)
print("Area:", square2.area())
print("Perimeter:", square2.perimeter())

print("\nCombined Area:")
print(square1 + square2)