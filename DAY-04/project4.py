
import random

choices = ["rock", "paper", "scissors"]

player = input("Enter rock, paper, or scissors: ").lower()

computer = random.choice(choices)

print("You chose:", player)
print("Computer chose:", computer)

if player not in choices:
    print("Invalid choice!")

elif player == computer:
    print("It's a Draw!")

elif (player == "rock" and computer == "scissors") or \
     (player == "paper" and computer == "rock") or \
     (player == "scissors" and computer == "paper"):
    print("You Win!")

else:
    print("Computer Wins!")
