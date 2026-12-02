import turtle
import math


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def get_x(self):
        return self.x

    def get_y(self):
        return self.y

    def draw(self, turtle):
        turtle.penup()
        turtle.goto(self.x, self.y - 5)
        turtle.setheading(0)
        turtle.pendown()
        turtle.circle(5)
        turtle.penup()

    def move(self, dist):
        self.x += dist
        self.y += dist

    def __str__(self):
        return f"({self.x}, {self.y})"

    def distance_from_origin(self):
        return math.sqrt(self.x ** 2 + self.y ** 2)

    def distance(self, other):
        dx = self.x - other.x
        dy = self.y - other.y
        return math.sqrt(dx ** 2 + dy ** 2)

    def is_same(self, other):
        return self.x == other.x and self.y == other.y


def main():
    # Problem 1
    p = Point(50, 100)

    print(p)
    print(p.get_x())
    print(p.get_y())

    #t = turtle.Turtle()
    p.draw(turtle)

    p.move(30)
    print(p)
    p.draw(turtle)

    # Problem 2
    p1 = Point(0, 0)
    p2 = Point(3, 4)
    p3 = Point(3, 4)

    print(p2.distance_from_origin())
    print(p1.distance(p2))
    print(p1.is_same(p2))
    print(p2.is_same(p3))

    turtle.done()


if __name__ == "__main__":
    main()