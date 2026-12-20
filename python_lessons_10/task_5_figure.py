PI = 3.14159

class Figure:
    def calculate_area(self):
        pass

class Square(Figure):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side ** 2

class Circle(Figure):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return PI * (self.radius ** 2)

if __name__ == "__main__":
    figures = [
        Square(4),
        Circle(3),
    ]

    for figure in figures:
        print(figure.calculate_area())