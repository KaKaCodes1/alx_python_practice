class Dog:
    def make_sound(self):
        return "I woof!"

class Cat:
    def make_sound(self):
        return "I meaow!"

class Bird:
    def make_sound(self):
        return "I chirp!"

# Polymorphic behavior using duck typing
def let_em_speak(obj):
    return obj.make_sound()

animals = [Dog(), Cat(), Bird()]

for animal in animals:
    print(let_em_speak(animal))

