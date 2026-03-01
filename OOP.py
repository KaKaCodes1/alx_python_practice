class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def displayInfo(self):
        info = print(f"My name is {self.name} and I'm {self.age} years old")
        return info
    

Student1 = Student("Hamisi Juma", 21)
Student1.displayInfo()

class ProductCatalog:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quatity = quantity

    def totalAmount(self):
        total = self.price * self.quatity
        totalinfo = print(f"The total amount you'll pay for {self.quatity} {self.name} each for {self.price} is {total} ")
        return totalinfo
    
product1 = ProductCatalog("Soaps", 250, 2)
product1.totalAmount()