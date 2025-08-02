import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 150.")

    # Generate a random number between 1 and 150
    secret_number = random.randint(1, 150)
    attempts = 0

    while True:
        # Get the player's guess
        guess = int(input("Take a guess: "))
        attempts += 1

        # Check if the guess is correct
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts!")
            break

number_guessing_game()