import math


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x!r}, {self.y!r})"

    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Vector(self.x * scalar, self.y * scalar)
        return NotImplemented

    def __rmul__(self, scalar):
        return self * scalar

    def __eq__(self, other):
        if isinstance(other, Vector):
            return self.x == other.x and self.y == other.y
        return NotImplemented

    def __abs__(self):
        return math.hypot(self.x, self.y)


v = Vector(1, 2)
w = Vector(3, 4)
print(v + w)          # Vector(4, 6)
print(v * 3)          # Vector(3, 6)
print(2 * v)          # Vector(2, 4)
print(abs(w))         # 5.0
print(v + v == v * 2) # True

