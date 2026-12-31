class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * (self.radius ** 2)
    def perimeter(self):
        pass
r = float(input("Enter radius: "))
my_circle = Circle(r)
print(my_circle.area())