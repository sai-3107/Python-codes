import random

secret = random.randint(1, 100)
guess = 0
attempts = 0

print("Guess the number between 1 and 100")

while guess != secret:
    guess = int(input("Enter your guess: "))
    attempts = attempts + 1

    if guess > secret:
        print("Too high! Try again.")
    elif guess < secret:
        print("Too low! Try again.")
    else:
        print("Correct! You guessed it in", attempts, "attempts.")
