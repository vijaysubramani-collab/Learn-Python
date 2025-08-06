# Lesson 13: String Magic
# There are many cool things we can do with text!

# String methods
message = "Hello Anya Arcot"
print("Original:", message)
print("Uppercase:", message.upper())
print("Lowercase:", message.lower())
print("Replace Anya with Python:", message.replace("Anya", "Python"))

# Checking what's in a string
if "Anya" in message:
    print("Found Anya in the message!")

# Splitting strings into lists
sentence = "I love Python programming"
words = sentence.split()
print("Words in sentence:", words)

# Joining lists into strings
my_hobbies = ["reading", "drawing", "coding", "playing"]
hobby_sentence = ", ".join(my_hobbies)
print("My hobbies are:", hobby_sentence)

# EXERCISE:
# 1. Create a sentence about your favorite day
# 2. Make it uppercase and lowercase
# 3. Split it into words and print each word
# 4. Check if the word "fun" is in your sentence