class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"{self.name} is {self.age}"
    def __del__(self):
        print (f"Goodbye {self.name}")

guy = Person("Hamisi", 21)
print(guy)
#delete the object
del guy


