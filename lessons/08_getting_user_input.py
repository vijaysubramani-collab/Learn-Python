# Lesson 8: Getting User Input
# We can ask the user to type something
# This makes our programs interactive!

# Asking for the user's name
name = input("What is your name? ")
print("Nice to meet you,", name)

# Asking for a number
age = input("How old are you? ")
print("Wow, you are", age, "years old!")

# Using the input in math (need to convert to number)
favorite_number = int(input("What's your favorite number? "))
bigger_number = favorite_number + 10
print("Your number plus 10 is:", bigger_number)

# EXERCISE:
# 1. Ask the user for their favorite color
# 2. Ask them for their favorite animal  
# 3. Print a sentence using both answers