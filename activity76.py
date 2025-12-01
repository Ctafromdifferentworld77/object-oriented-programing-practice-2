class Circle:
    def init(self, radius):
        self.radius = radius

    def area(self):
        return 3.1416 * (self.radius ** 2)

    def perimeter(self):
        return 2 * 3.1416 * self.radius


# Create object
c1 = Circle(5)

# Call methods
print("Area of circle:", c1.area())
print("Perimeter of circle:",(c1.perimeter()))