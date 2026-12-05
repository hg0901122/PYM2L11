import random
playing = True
number = str(random.randint(0, 9))

print("""Welcome to the number guessing game!
You will be asked to enter a number shortly,
Wrong nuber gives you a second try and
correct number gives you the win.""")



while playing is True:
    guess = input("Enter your number:")
    if number == guess:
        print("You have won!!!")
        print("The secret number was indeed: ",number)
        break
    else:
        print("Try again.")