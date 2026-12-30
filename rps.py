
#------------MY CODE----------#
import random

choices = ["rock", "paper", "scissor"]

while True:
    try:
        computer = random.choice(choices)

        user = input("Rock, Paper, Scissor: ").lower()

        if user not in choices:
            raise ValueError("Invalid input!")

        print("You chose:", user)
        print("Computer chose:", computer)

        if user == computer:
            print("It's a Tie!")

        elif user == "rock" and computer == "paper":
            print("You lose!")

        elif user == "rock" and computer == "scissor":
            print("You win!")

        elif user == "paper" and computer == "rock":
            print("You win!")

        elif user == "paper" and computer == "scissor":
            print("You lose!")

        elif user == "scissor" and computer == "rock":
            print("You lose!")

        elif user == "scissor" and computer == "paper":
            print("You win!")

    except ValueError as e:
        print(e)
        continue

    play_again = input("Do you want to play again? ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break


#-------------MENTORS CODE------------#
# import random

# ROCK = 'r'
# SCISSORS = 's'
# PAPER = 'p'
# emojis = { ROCK: '🪨', SCISSORS: '✂️', PAPER: '📃' }
# choices = tuple(emojis.keys())

# def get_user_choice():
#   while True:
#     user_choice = input('Rock, paper, or scissors? (r/p/s): ').lower()
#     if user_choice in choices:
#       return user_choice      
#     else:
#       print('Invalid choice!')
      
# def display_choices(user_choice, computer_choice):
#   print(f'You chose {emojis[user_choice]}')
#   print(f'Computer chose {emojis[computer_choice]}')


# def determine_winner(user_choice, computer_choice):
#   if user_choice == computer_choice:
#     print('Tie!')
#   elif (
#     (user_choice == ROCK and computer_choice == SCISSORS) or 
#     (user_choice == SCISSORS and computer_choice == PAPER) or 
#     (user_choice == PAPER and computer_choice == ROCK)):
#     print('You win')
#   else:
#     print('You lose')  

# def play_game():
#   while True:
#     user_choice = get_user_choice()

#     computer_choice = random.choice(choices)

#     display_choices(user_choice, computer_choice)

#     determine_winner(user_choice, computer_choice)

#     should_continue = input('Continue? (y/n): ').lower()
#     if should_continue == 'n':
#       break

# play_game()