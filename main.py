# Application Geometry Game

import turtle
from random import randint


class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, rectangle):
        if (
            rectangle.point1.x < self.x < rectangle.point2.x
            and rectangle.point1.y < self.y < rectangle.point2.y
        ):
            return True
        else:
            return False


class Rectangle:

    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def area(self):
        return (self.point2.x - self.point1.x) * (self.point2.y - self.point1.y)


class GuiRectangle(Rectangle):

    def draw(self, canvas):
        canvas.penup()
        canvas.goto(self.point1.x, self.point1.y)
        canvas.pendown()
        canvas.goto(self.point2.x, self.point1.y)
        canvas.goto(self.point2.x, self.point2.y)
        canvas.goto(self.point1.x, self.point2.y)
        canvas.goto(self.point1.x, self.point1.y)


class GuiPoint(Point):

    def draw(self, canvas):
        canvas.penup()
        canvas.goto(self.x, self.y)
        canvas.pendown()
        canvas.dot(10, "red")


# Create rectangle object
rectangle = GuiRectangle(
    Point(randint(0, 9), randint(0, 9)), Point(randint(10, 19), randint(10, 19))
)

# Print rectangle coordinates
print(
    "Rectangle Coordinates: ",
    rectangle.point1.x,
    ",",
    rectangle.point1.y,
    "and",
    rectangle.point2.x,
    ",",
    rectangle.point2.y,
)

# Get point and area from user
user_point = GuiPoint(float(input("Guess x: ")), float(input("Guess y: ")))
user_area = float(input("Guess rectangle area: "))

# Print out the game result
print("Your point was inside rectangle: ", user_point.falls_in_rectangle(rectangle))
print("Your area was off by: ", rectangle.area() - user_area)

if user_point.falls_in_rectangle(rectangle):
    print("Congratulations! Your point is inside the rectangle.")
else:
    print("Sorry, your point is outside the rectangle.")

if rectangle.area() == user_area:
    print("Great job! Your area guess is correct.")
else:
    print(f"Your area guess is off by: {abs(rectangle.area() - user_area)}")

# Draw the rectangle using turtle graphics
my_turtle = turtle.Turtle()


rectangle.draw(canvas=my_turtle)
print(
    "Rectangle Coordinates: ",
    rectangle.point1.x,
    ",",
    rectangle.point1.y,
    "and",
    rectangle.point2.x,
    ",",
    rectangle.point2.y,
)

user_point.draw(canvas=my_turtle)

turtle.done()
