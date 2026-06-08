import random

while True:
    print("\n=== Snake Water Gun Game ===")
    print("1. Snake")
    print("2. Water")
    print("3. Gun")

    computer = random.randint(1, 3)
    user = int(input("Enter your choice (1-3): "))

    if user < 1 or user > 3:
        print("Invalid choice! Please enter 1, 2, or 3.")
        continue

    if user == 1:
        print("You chose: Snake")
    elif user == 2:
        print("You chose: Water")
    else:
        print("You chose: Gun")

    if computer == 1:
        print("Computer chose: Snake")
    elif computer == 2:
        print("Computer chose: Water")
    else:
        print("Computer chose: Gun")

    if user == computer:
        print("It's a Tie!")

    elif (user == 1 and computer == 2) or \
         (user == 2 and computer == 3) or \
         (user == 3 and computer == 1):
        print("🎉 You Win!")

    else:
        print("💻 Computer Wins!")

    play_again = input("Do you want to play again? (yes/no): ")

    if play_again.lower() != "yes":
        print("Thanks for playing!")
        break