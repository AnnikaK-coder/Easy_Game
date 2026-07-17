import random

# 1. Setup the game options
options = ["rock", "paper", "scissors"]

# 2. Get choices
user_choice = input("Enter rock, paper, or scissors: ").lower()
computer_choice = random.choice(options)

print(f"\nYou chose: {user_choice}")
print(f"Computer chose: {computer_choice}\n")

# 3. Determine the winner
if user_choice == computer_choice:
    print("It's a tie!")
elif user_choice == "rock" and computer_choice == "scissors":
    print("You win! Rock smashes scissors.")
elif user_choice == "paper" and computer_choice == "rock":
    print("You win! Paper covers rock.")
elif user_choice == "scissors" and computer_choice == "paper":
    print("You win! Scissors cut paper.")
else:
    print("Computer wins! Better luck next time.")
