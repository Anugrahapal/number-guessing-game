import random

print("=======NUMBER GUESSING GAME=======")
while True:
    secret_number = random.randint(1, 100)
    guesses = []
    attempts = 0
    max_attempts = 10

    

    print("Computer has selected a number between 1 and 100.")
    print("You have only 10 attempts.")

    # Start the game
    while attempts < max_attempts:

        try:
            guess = int(input("\nEnter your guess: "))
            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                print("Remaining Attempts:", max_attempts - attempts)
                continue
            guesses.append(guess)
            attempts += 1

            if guess == secret_number:
                print("\nCongratulations! You guessed correctly!")
                break
            elif guess > secret_number:
                print("Too High! Try a smaller number.")
            else:
                print("Too Low! Try a bigger number.")
            print("Remaining Attempts:", max_attempts - attempts)
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            print("Remaining Attempts:", max_attempts - attempts)

    # Game over condition
    print("\n========== GAME RESULT ==========")
    if guess == secret_number:
        print("Result! You won")
    else:
        print("Result! Game over")

    print("Computer's Number:", secret_number)
    print("Your Last Guess:", guess)
    print("Your guesses:", guesses)
    print("Total Attempts Used:", attempts)
    print("Remaining Attempts:", max_attempts - attempts)
    print("=================================")

    # Ask user to play again
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again in ["yes", "y"]:
            print("\n========== THANK YOU FOR PLAYING AGAIN ==========")
            break

        elif play_again in ["no", "n"]:
            print("========== THANK YOU FOR PLAYING ==========")
            exit()

        else:
            print("Invalid input! Please enter yes or no.")
