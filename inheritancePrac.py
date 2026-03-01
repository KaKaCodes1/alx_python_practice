#Single Inheritance
class Shape:
    def calc_area():
        pass

class Rectangle(Shape):
    def __init__(self):
        super().__init__()
        self.length = ""
        self.width = ""
    def enter_inputs(self):
        self.length = int(input("Enter length: "))
        self.width = int(input("Enter width: "))
    def calc_area(self):
        return self.length * self.width
    
shape1 = Rectangle()

shape1.enter_inputs()
area = shape1.calc_area()
print(area)

#Multiple Inheritance
class Bird:
    def fly(self):
        return "I fly so high"
    
class Mammal:
    def run(self):
        return "I run fast"
    
class Bat(Bird, Mammal):
    pass

bat1 = Bat()
print(bat1.fly())
print(bat1.run())
    