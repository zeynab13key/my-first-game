import random
options = ["rock" , "paper" , "scissors"]
while True:
    user_choice = input("Enter rock, paper, or scissors: ")
    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        print("it's a tie")
    elif (user_choice == "rock" and computer_choice == "scissors") or\
         (user_choice == "paper" and computer_choice == "rock") or\
         (user_choice == "scissors" and computer_choice == "paper"):
         print("you win")

    else:
        print("you lost")