import random

while True:
    c = ["Rock", "Paper", "Scissors"]

    u = input("Enter choice (r/p/s): ").lower()

    if u == "r":
        u = "Rock"
    elif u == "p":
        u = "Paper"
    elif u == "s":
        u = "Scissors"
    else:
        print("Invalid choice!")
        continue

    com = random.choice(c)

    print("You:", u)
    print("Computer:", com)

    if u == com:
        print("Tie")
    elif (u == "Rock" and com == "Scissors") or \
         (u == "Scissors" and com == "Paper") or \
         (u == "Paper" and com == "Rock"):
        print("You Won!")
    else:
        print("You Lose!")

    if input("Play again? (y/n): ").lower() != "y":
        break