# Lesson 14: Random Fun
# Sometimes we want our programs to be unpredictable
# We use the random module for this!

import random

# Random numbers
random_number = random.randint(1, 10)
print("Random number between 1 and 10:", random_number)

# Random choices from a list
colors = ["red", "blue", "green", "yellow", "purple"]
random_color = random.choice(colors)
print("Today's lucky color is:", random_color)

# Shuffling a list
my_list = ["apple", "banana", "cherry", "date"]
print("Original list:", my_list)
random.shuffle(my_list)
print("Shuffled list:", my_list)

# Magic 8-ball game
answers = ["Yes", "No", "Maybe", "Ask again later", "Definitely!"]
question = input("Ask the magic 8-ball a question: ")
magic_answer = random.choice(answers)
print("Magic 8-ball says:", magic_answer)

# EXERCISE:
# 1. Create a list of your favorite foods
# 2. Let the computer randomly pick what you should eat for lunch
# 3. Create a random number guessing game