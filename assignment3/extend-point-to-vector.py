import math


class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Parent({self.x}, {self.y})"

    def distance_to(self, other):
        return math.sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


class Vector(Point):

    def __str__(self):
        return f"Vector<{self.x}, {self.y}>"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)


p1 = Point(5, 2)
p2 = Point(3, 6)

print("Points:")
print(p1)
print(p2)
print("Equal?", p1 == p2)
print("Distance:", p1.distance_to(p2))

v1 = Vector(7, 1)
v2 = Vector(3, 7)
print(v1)
print(v2)

v3 = v1 + v2
print("v1 + v2 =", v3)
print(v1 == Vector(1, 1))
