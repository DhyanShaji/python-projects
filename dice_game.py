import random #usee random module to generate random numbers

while True: #while loop for continuation

    choice = input("Enter (y/n): ").lower()
                                            #if while loop is used here it will create an infine loop
    if choice == "y":
        die1 = random.randint(1, 6) #generate random numbers
        die2 = random.randint(1, 6)
        print(f"({die1}, {die2})")

    elif choice == "n":
        print("Thank you for playing")
        break

    else:
        print("Invalid choice. Please enter y or n.")