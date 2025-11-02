import random

def main():
    while True:
        number_to_guess = random.randint(1, 100)
        attempts = 0
        max_attempts = 7

        print("\nWelcome to the Guessing Game!")
        print("I have selected a number between 1 and 100.")
        print(f"You have {max_attempts} attempts to guess it.\n")

        while attempts < max_attempts:
            try:
                guess = int(input("Enter your guess: "))
                attempts += 1

                if guess < 1 or guess > 100:
                    print("Please guess a number between 1 and 100.")
                    continue

                if guess < number_to_guess:
                    print("Too low!\n")
                elif guess > number_to_guess:
                    print("Too high!\n")
                else:
                    print(f"Congratulations! You guessed the number {number_to_guess} in {attempts} attempts.")
                    break
            except ValueError:
                print("Invalid input. Please enter a valid integer.\n")

        if attempts == max_attempts and guess != number_to_guess:
            print(f"Sorry, you've used all your attempts. The number was {number_to_guess}.")

        play_again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if play_again != 'y':
            print("Thanks for playing! Goodbye!")
            break

main()
