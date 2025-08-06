# Lesson 6: Counting and Repeating
# Sometimes we want to do something many times
# We use "for loops" to repeat actions

# Counting from 1 to 5
print("Let's count!")
for number in range(1, 6):
    print("Count:", number)

# Going through a list
pets = ["cat", "dog", "hamster", "fish"]
print("\nMy pets:")
for pet in pets:
    print("I love my", pet)

# Repeating something exact times
print("\nSaying hello 3 times:")
for i in range(3):
    print("Hello Anya!")

# EXERCISE:
# 1. Count from 1 to 10
# 2. Make a list of your favorite snacks and print each one
# 3. Print your name 5 times using a loop