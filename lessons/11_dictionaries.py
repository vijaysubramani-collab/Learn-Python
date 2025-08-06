# Lesson 11: Dictionaries - Information Pairs
# Dictionaries store information in pairs
# Like a real dictionary: word and meaning

# Creating a dictionary about yourself
me = {
    "name": "Anya Arcot",
    "age": 8,
    "grade": "3rd",
    "favorite_color": "purple"
}

# Getting information from the dictionary
print("My name is:", me["name"])
print("I am", me["age"], "years old")
print("I'm in", me["grade"], "grade")

# Adding new information
me["favorite_subject"] = "math"
me["pet"] = "goldfish"

print("My favorite subject is:", me["favorite_subject"])
print("My pet is a:", me["pet"])

# EXERCISE:
# 1. Create a dictionary about your best friend
# 2. Include their name, age, and favorite hobby
# 3. Add their favorite food to the dictionary
# 4. Print all the information