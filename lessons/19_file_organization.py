# Lesson 19: File Organization and Modules
# As programs get bigger, we organize code into modules
# Modules are separate Python files we can use

import os
import json

# Working with JSON (a way to store data)
student_data = {
    "name": "Anya Arcot",
    "age": 8,
    "subjects": ["math", "science", "reading"],
    "grades": {"math": 95, "science": 88, "reading": 92}
}

# Saving data to a JSON file
with open("student_data.json", "w") as file:
    json.dump(student_data, file, indent=2)
print("Saved student data to file!")

# Reading data from JSON file
with open("student_data.json", "r") as file:
    loaded_data = json.load(file)

print("Loaded data:", loaded_data)
print("Student name:", loaded_data["name"])
print("Math grade:", loaded_data["grades"]["math"])

# Working with directories
def organize_files():
    # Create a directory for school work
    if not os.path.exists("school_work"):
        os.makedirs("school_work")
        print("Created school_work directory!")
    
    # Create subject subdirectories
    subjects = ["math", "science", "reading"]
    for subject in subjects:
        subject_dir = os.path.join("school_work", subject)
        if not os.path.exists(subject_dir):
            os.makedirs(subject_dir)
            print("Created", subject, "directory!")

organize_files()

# EXERCISE:
# 1. Create a dictionary with information about your family
# 2. Save it to a JSON file
# 3. Load it back and print one piece of information