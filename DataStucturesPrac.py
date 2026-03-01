# Exercise 1: Create a list to store names of your favorite fruits. Write code to access the second element and print it.
fruits = ["Grapes", "Oranges", "Apples", "Bananas", "Mangoes"]
print(f"2nd favorite fruit is {fruits[1]}")

# Exercise 2: Define a dictionary to store information about your favorite book
favouriteBook = {
    "title" : "I'm glad my mom died",
    "author" : "Jennete McCurdy",
    "genre" : "Biography"
    }
print("What is the genre of your favourite book?", favouriteBook.get("genre"))

# Exercise 3: Write a program to generate a random set of numbers between 1 and ten. 
# Use set operations to remove duplicates and display the unique numbers.
import random
numbers = random.choices(range(1,11), k=15)
print(numbers)
print(type(numbers))
newSet = set(numbers)
print(newSet)