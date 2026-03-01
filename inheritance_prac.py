class Animal:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed
    def eat(self):
        print (f"{self.name} eats")
    def sleep(self):
        print (f"{self.name} sleeps")
    def __str__(self):
        return f"{self.name} is a {self.breed}"
    
class Dog(Animal):
    def bark(self):
        print ("Wooof!")

dog1 = Dog("Bobby", "German Shephard")
animal2 = Animal("Mooo","Freshian")

print(dog1)
print(animal2)

dog1.bark()
dog1.eat()
dog1.sleep()
animal2.bark()
animal2.eat()
animal2.sleep()