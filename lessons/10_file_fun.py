# Lesson 10: File Fun
# We can save information to files and read it back
# Like writing in a digital notebook

import os

# Writing to a file
with open("my_diary.txt", "w") as file:
    file.write("Dear Diary,\n")
    file.write("Today I learned Python!\n")
    file.write("It's really fun!\n")

print("I wrote in my diary!")

# Reading from the file
with open("my_diary.txt", "r") as file:
    diary_content = file.read()
    print("Here's what I wrote:")
    print(diary_content)

# Adding more to the file
with open("my_diary.txt", "a") as file:
    file.write("Python makes me happy!\n")

print("I added more to my diary!")

# EXERCISE:
# 1. Create a file called "my_story.txt"
# 2. Write a short story about your day
# 3. Read it back and print it