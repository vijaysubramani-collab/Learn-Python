# Lesson 16: Classes and Objects
# Classes are like blueprints for creating objects
# Objects are things that have properties and can do actions

# Creating a simple class
class Pet:
    def __init__(self, name, animal_type):
        self.name = name
        self.type = animal_type
        self.happiness = 50
    
    def feed(self):
        self.happiness += 10
        print(self.name, "is happy! Happiness:", self.happiness)
    
    def play(self):
        self.happiness += 15
        print(self.name, "loves playing! Happiness:", self.happiness)
    
    def introduce(self):
        print("Hi! I'm", self.name, "and I'm a", self.type)

# Creating objects (instances) of the class
my_cat = Pet("Whiskers", "cat")
my_dog = Pet("Buddy", "dog")

# Using the objects
my_cat.introduce()
my_dog.introduce()

my_cat.feed()
my_dog.play()

# EXERCISE:
# 1. Create a Student class with name and grade properties
# 2. Add a method that lets the student introduce themselves
# 3. Create two student objects and have them introduce themselves