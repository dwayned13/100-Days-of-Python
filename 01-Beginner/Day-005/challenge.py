# Project 005 - Number Guessing Game
## Build a game where the computer randomly selects a number and the player attempts to guess it.

# import the random module to generate
import random

print("=" * 40)
print("NUMBER GUESSING GAME".center(40))
print("=" * 40)

# display the game instructions to the player
print("Guess a number between 1 and 100")
print()

# randomly select a secret # between 1 and 100
secretNumber = random.randint(1, 100)

# track how many guesses the player makes
attempts = 0

# Continue the game until the player guesses
while True:

    # ask the player to guess the secret #
    guess = int(input("Enter your guess: "))

    # increase the attempt counter after each guess
    attempts += 1

    # check if the player's guess is too low
    if guess < secretNumber:
        print("Too low!")

    # check if player's guess is too high
    elif guess > secretNumber:
        print("Too high!")

    # Otherwise, the player guessed correctly
    else:
        print("Correct!")

        break

    print()

# Dispkay the final results
print()
print(" GAME RESULTS ".center(40, "="))
print(f"Secret number: {secretNumber}")
print(f"Total attempts: {attempts}")
print("=" * 40)    