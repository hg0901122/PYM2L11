import random
while True:
    user_action = input("Expected inputs: 'rock', 'paper', or 'scissors': ")
    possible_actions = ["rock", "paper", "scissors"]
    computer_action = random.choice(possible_actions)
    print(f"You choice: {user_action}  Computer choice: {computer_action}")
    if user_action == computer_action:
        print("It's a tie")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("You win!")
        else:
            print("You lose")
    elif user_action == "paper":
        if computer_action == "rock":
            print("You win!")
        else:
            print("You lose")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("You win!")
        else:
            print("you lose")
    else:
        print("Input incorrect - please try again.")
    play_again = input("Do you want to play again? (y/n): ")
    if play_again != "y":
        break