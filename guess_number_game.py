print("---------WELCOME TO GUESS THE NUMBER GAME---------")

import random
def play_game():
    number = random.randint(1, 50)
    attempts = 0
    score = 0
    max_attempts = 5
    won = False

    print("\nI have selected a number between 1 and 50.")

    while attempts < max_attempts:

        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid integer!")
            continue

        if guess < 1 or guess > 50:
            print("Guess must be between 1 and 50.")
            continue

        attempts += 1

        if guess < number:
            print("Too Low! Try a higher number.")
            score -= 1

        elif guess > number:
            print("Too High! Try a lower number.")
            score -= 1

        else:
            print(f"Congratulations! You guessed {number}!")
            score += 10
            won = True
            break

        print(f"Attempts left: {max_attempts - attempts}")

    if not won:
        print(f"Game Over! The correct number was {number}.")

    print(f"Final Score: {score}")



def instructions():
    print("-----Here are the instructions for the Guess the Number Game:-------")
    print("1. The computer will generate a random number between 1 and 100.")
    print("2. You must guess the secret number within the given attempts.")
    print("3. After each guess, you will receive a hint:")
    print("   - Too High: Guess a smaller number.")
    print("   - Too Low: Guess a bigger number.")
    print("   - Correct: Congratulations! You earn 1 point.")
    print("4. Every incorrect guess deducts 1 point.")
    print("5. After a correct guess, a new secret number is generated.")
    print("6. Your remaining attempts will continue for the next number.")
    print("7. The game ends when all attempts are used.")
    print("8. Your final score will be displayed at the end.")
    print("6. Have fun and good luck!")
    print("---------------------------------------------------")
def exit_game():
    print("Thank you for playing! Goodbye!")

 

if __name__ == "__main__":

    while True:

        print("\nMENU")
        print("1. Play Game")
        print("2. Instructions")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            play_game()

        elif choice == "2":
            instructions()

        elif choice == "3":
            exit_game()
            break

        else:
            print("Invalid choice! Please select 1, 2 or 3.")
