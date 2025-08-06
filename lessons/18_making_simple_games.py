# Lesson 18: Making Simple Games
# Let's combine everything we've learned to make games!

import random

# Number guessing game
def number_guessing_game():
    secret = random.randint(1, 20)
    attempts = 0
    max_attempts = 5
    
    print("I'm thinking of a number between 1 and 20!")
    print("You have", max_attempts, "attempts to guess it.")
    
    while attempts < max_attempts:
        try:
            guess = int(input("Your guess: "))
            attempts += 1
            
            if guess == secret:
                print("Congratulations! You got it in", attempts, "attempts!")
                return
            elif guess < secret:
                print("Too low!")
            else:
                print("Too high!")
                
            print("Attempts remaining:", max_attempts - attempts)
            
        except ValueError:
            print("Please enter a valid number!")
    
    print("Game over! The number was", secret)

# Rock, Paper, Scissors
def rock_paper_scissors():
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)
    
    print("Let's play Rock, Paper, Scissors!")
    user_choice = input("Choose rock, paper, or scissors: ").lower()
    
    print("You chose:", user_choice)
    print("Computer chose:", computer_choice)
    
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or (user_choice == "paper" and computer_choice == "rock") or (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("Computer wins!")

# Play the games!
print("=== NUMBER GUESSING GAME ===")
number_guessing_game()

print("\n=== ROCK PAPER SCISSORS ===")
rock_paper_scissors()