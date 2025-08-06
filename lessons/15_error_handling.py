# Lesson 15: Error Handling
# Sometimes things go wrong in programs
# We can handle errors gracefully with try/except

# Handling division by zero
try:
    number = 10
    divide_by = 0
    result = number / divide_by
    print("Result:", result)
except ZeroDivisionError:
    print("Oops! Can't divide by zero!")

# Handling invalid input
try:
    age = int(input("Enter your age: "))
    print("Next year you'll be", age + 1)
except ValueError:
    print("That's not a valid number!")

# Multiple error types
try:
    numbers = [1, 2, 3]
    index = int(input("Which number do you want (0, 1, or 2)? "))
    print("You chose:", numbers[index])
except ValueError:
    print("Please enter a number!")
except IndexError:
    print("That index doesn't exist!")

# EXERCISE:
# 1. Create a program that asks for two numbers and divides them
# 2. Handle the case where the user enters text instead of numbers
# 3. Handle the case where they try to divide by zero