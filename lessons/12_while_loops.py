# Lesson 12: While Loops - Keep Going!
# While loops keep repeating as long as something is true
# Like "keep playing until it's bedtime"

# Counting down from 5
countdown = 5
print("Rocket countdown:")
while countdown > 0:
    print(countdown, "...")
    countdown = countdown - 1
print("Blast off!")

# Playing a guessing game
secret_number = 7
guess = 0
print("\nGuessing game! The secret number is between 1 and 10")

while guess != secret_number:
    guess = int(input("What's your guess? "))
    if guess == secret_number:
        print("You got it! The number was", secret_number)
    else:
        print("Try again!")

# EXERCISE:
# 1. Make a countdown from 10 to 1
# 2. Create a loop that keeps asking for your favorite animal until you type "quit"