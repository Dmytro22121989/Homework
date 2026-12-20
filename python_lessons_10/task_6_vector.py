class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x - other.x, self.y - other.y)

    def __eq__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Wektor2D({self.x}, {self.y})"

if __name__ == "__main__":
    v1 = Vector2D(3, 4)
    v2 = Vector2D(1, 2)
    v3 = Vector2D(3, 4)

    print("v1:", v1)
    print("v2:", v2)
    print("v3:", v3)
    print("v1 + v2:", v1 +v2)
    print("v1 - v2:", v1 - v2)
    print("v1 == v2:", v1 == v2)
    print("v1 == v3:", v1 == v3)