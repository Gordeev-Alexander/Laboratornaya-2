import math

class Octagon:
    def __init__(self, inner_radius=0.0):
        self.innerRadius = inner_radius

    def set_inner_radius(self, value):
        self.innerRadius = value

    def get_inner_radius(self):
        return self.innerRadius

    def calculate_perimeter(self):
        return 16 * self.innerRadius * math.tan(math.pi / 8)

    def calculate_area(self):
        return 8 * (self.innerRadius ** 2) * math.tan(math.pi / 8)

if __name__ == "__main__":
    r = float(input("Введите внутренний радиус восьмиугольника: "))

    octagon = Octagon()
    octagon.set_inner_radius(r)

    print("\nРезультаты:")
    print(f"Периметр: {octagon.calculate_perimeter():.2f}")
    print(f"Площадь:  {octagon.calculate_area():.2f}")