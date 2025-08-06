# Lesson 20: Your Python Journey Continues!
# Congratulations! You've learned so much about Python!
# Let's create a final project that uses many concepts

import random
import json
import datetime

class PythonLearner:
    def __init__(self, name):
        self.name = name
        self.skills = []
        self.projects_completed = 0
        self.start_date = datetime.date.today()
    
    def learn_skill(self, skill):
        if skill not in self.skills:
            self.skills.append(skill)
            print("Congratulations! You learned:", skill)
    
    def complete_project(self):
        self.projects_completed += 1
        print("Project completed! Total projects:", self.projects_completed)
    
    def show_progress(self):
        days_learning = (datetime.date.today() - self.start_date).days
        print("\n===", self.name + "'s Python Journey ===")
        print("Learning for:", days_learning, "days")
        print("Skills mastered:", len(self.skills))
        print("Skills:", ", ".join(self.skills))
        print("Projects completed:", self.projects_completed)
    
    def save_progress(self):
        data = {
            "name": self.name,
            "skills": self.skills,
            "projects": self.projects_completed,
            "start_date": str(self.start_date)
        }
        with open(self.name + "_progress.json", "w") as file:
            json.dump(data, file, indent=2)
        print("Progress saved!")

# Create your learning journey
learner = PythonLearner("Anya Arcot")

# Add all the skills you've learned!
python_skills = [
    "Print statements", "Variables", "Math operations", "Strings",
    "Lists", "For loops", "If statements", "User input", "Functions",
    "File operations", "Dictionaries", "While loops", "String methods",
    "Random numbers", "Error handling", "Classes", "Working with time",
    "Game programming", "JSON files", "Code organization"
]

print("Adding all your Python skills...")
for skill in python_skills:
    learner.learn_skill(skill)

learner.complete_project()  # This lesson counts as a project!
learner.show_progress()
learner.save_progress()

# A final message
print("\nAmazing work,", learner.name + "!")
print("You've completed 20 Python lessons and learned so much!")
print("Keep practicing and building cool projects!")
print("Remember: The best way to learn programming is by doing it!")

# FINAL EXERCISE:
# 1. Think of a program you'd like to create
# 2. Write down what skills from these lessons you would use
# 3. Start building it step by step!
# 4. Keep learning and having fun with Python!