
##--------MY CODE---------##

# number = 60

# while True:

#     user = int(input("Enter a number between 1 and 100: "))

#     if user == number:
#         print("Correct! You guessed it.")
#         break

#     elif user < 1 or user > 100:
#         print("Invalid input. Enter between 1 and 100.")

#     elif user < 50:
#         print("Too low!")

#     elif user < 55:
#         print("Almost guessed it, go higher!")

#     elif user < 60:
#         print("Almost guessed it, a little higher!")

#     elif user <= 65:
#         print("Almost guessed it, go lower!")

#     else:
#         print("Too high!")

import random

number_to_guess = random.randint(1, 100)

while True:
    try:
        guess = int(input("Guess the number between 1 and 100: "))

        if guess < number_to_guess:
            print("Too low!")

        elif guess > number_to_guess:
            print("Too high!")

        else:
            print("Congratulations! You guessed the number.")
            break

    except ValueError:
        print("Please enter a valid number.")