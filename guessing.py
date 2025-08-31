import random

# Generate a random number
secret_number = random.randint(1, 100)
max_guesses = 4
attempts = 0

print("🎯 Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
print(f"You only have {max_guesses} attempts. Good luck!\n")

# Loop for guessing
while attempts < max_guesses:
    guess = int(input(f"Attempt {attempts + 1}: Enter your guess: "))
    attempts += 1

    if guess < secret_number:
        print("Too low!\n")
    elif guess > secret_number:
        print("Too high!\n")
    else:
        print(f"🎉 Correct! The number was {secret_number}.")
        print(f"You guessed it in {attempts} attempt(s).")
        break
else:
    # This runs if the user uses all attempts without guessing correctly
    print(f"❌ Out of attempts! The correct number was {secret_number}. Better luck next time!")
