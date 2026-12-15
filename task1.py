
import random

# Generate a random number
secret_number = random.randint(1, 10)

# Number of chances
chances = 3

print("==============================")
print("     GUESS THE NUMBER GAME")
print("==============================")

print("I have selected a number between 1 and 10.")
print("You have 3 chances to guess it!")

for i in range(chances):

    guess = int(input(f"\nAttempt {i + 1}: Enter your number: "))

    if guess == secret_number:
        print("Congratulations! You won!")
        break

    elif guess < secret_number:
        print("Too Low! Try a higher number.")

    else:
        print("Too High! Try a lower number.")

else:
    print("\nGame Over!")
    print("The correct number was:", secret_number)

print("\nThanks for playing!")
