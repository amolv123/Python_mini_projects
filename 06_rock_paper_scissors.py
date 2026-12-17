# Rock Paper Scissors
import random

choices = ["rock", "paper", "scissors"]
computer = random.choice(choices)
user = input("Choose rock, paper, or scissors: ").strip().lower()

if user not in choices:
    print("Invalid choice.")
else:
    print("Computer chose:", computer)
    if user == computer:
        print("It's a tie!")
    elif (user, computer) in [
        ("rock", "scissors"),
        ("paper", "rock"),
        ("scissors", "paper")
    ]:
        print("You win!")
    else:
        print("Computer wins!")
