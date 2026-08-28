from calculation import AddTwoNumbers
from calculation import AddMultipleNumbers
from calculation import Rectangle
from calculation import Square

print("================================")
print("Q1: Adding Two Numbers")
print("================================")

q1 = AddTwoNumbers()

print("10 + 20 =", q1.add(10, 20))

print("\n================================")
print("Q2: Adding Multiple Numbers")
print("================================")

q2 = AddMultipleNumbers()

print("10 + 20 + 30 + 40 =", q2.add(10, 20, 30, 40))


print("\n================================")
print("Q3: Rectangle Class")
print("================================")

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


print("\n================================")
print("Q4: Square Class")
print("================================")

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