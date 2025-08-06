# Lesson 9: Working with Functions
# Functions are like little machines that do specific jobs
# You can use them over and over again

# A simple function that says hello
def say_hello():
    print("Hello from my function!")

# Using the function
say_hello()

# A function that takes information (parameters)
def greet_person(name):
    print("Hello", name, "have a great day!")

# Using the function with different names
greet_person("Anya")
greet_person("Mom")
greet_person("Dad")

# A function that gives back an answer
def add_numbers(a, b):
    result = a + b
    return result

# Using the function and saving the answer
my_sum = add_numbers(5, 3)
print("5 + 3 =", my_sum)

# EXERCISE:
# 1. Create a function called 'say_favorite' that prints your favorite food
# 2. Create a function that takes a number and adds 5 to it
# 3. Use both functions!