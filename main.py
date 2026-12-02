"""
Exercise 1 

class Greeting:
    def __init__(self, name):
        self.name = name

    def say_hello(self):
        print(f"Hello, {self.name}!")

# Read user name
name =  input("Enter your name: ")

# Create a Greeting object
greeting = Greeting(name)
greeting.say_hello()

"""

""" 
Exercise 2 Rectangle 
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_perimeter(self):
        return 2 * (self.width + self.height)

    def calculate_area(self):
        return self.width * self.height

width = float(input("Enter width: "))
height = float(input("Enter height: "))

print(f"Perimeter: {Rectangle(width, height).calculate_perimeter()}")
print(f"Area: {Rectangle(width, height).calculate_area()}")
"""

"""
 Exercise 3: Equation Calculator
class EquationCalculator:
    def __init__(self, y, z):
        self.y = y
        self.z = z

    def calculate_x(self):
        if self.y == 0:
            raise ValueError("y cannot be zero.")
        if self.z == 0:
            raise ValueError("z cannot be zero.")
        if self.y + self.z == 0:
            raise ValueError("y + z cannot be zero.")
        return(self.y * self.z) / (self.y + self.z)

    def display_result(self):
        try:
            x = self.calculate_x()
            print(f"y = {self.y}, z = {self.z}")
            print(f"x = {x}")
        except ValueError as e:
            print(f"Error: {e}")

# Read input
try: 
    y = float(input("Enter y: "))
    z = float(input("Enter z: "))
    calc = EquationCalculator(y, z)
    calc.display_result()
except ValueError:
    print("Error: Please enter valid numbers.")

"""