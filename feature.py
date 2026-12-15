
import random
import time
import threading
import queue


def get_input_with_timeout(prompt, timeout):

    result = queue.Queue()

    def take_input():
        result.put(input(prompt))

    thread = threading.Thread(target=take_input, daemon=True)
    thread.start()

    start = time.time()

    while True:

        remaining = timeout - (time.time() - start)

        if remaining <= 0:
            return None

        try:
            return result.get(timeout=min(0.2, remaining))

        except queue.Empty:
            pass


def guess_the_number():

    print("\n========================================")
    print("          GUESS THE NUMBER GAME")
    print("========================================")

    print("\nWelcome to the Game!")
    print("Guess a number between 1 and 500.")
    print("You have 5 chances and 60 seconds.")
    print("Type 'help' for suggestions.")

    secret_number = random.randint(1, 500)

    chances = 5
    lower_limit = 1
    upper_limit = 500

    start_time = time.time()
    time_limit = 60

    won = False

    while chances > 0:

        remaining_time = int(time_limit - (time.time() - start_time))

        if remaining_time <= 0:
            break

        print("\n----------------------------------------")
        print("Chance:", 6 - chances, "of 5")
        print("Remaining Chances:", chances)
        print("Time Remaining:", remaining_time, "seconds")
        print("Suggested Range:", lower_limit, "to", upper_limit)

        print("\nSuggestion: Choose a number within the suggested range.")

        guess = get_input_with_timeout(
            "\nEnter your guess: ",
            remaining_time
        )

        if guess is None:
            print("\nTime is over!")
            break

        guess = guess.strip().lower()

        if guess == "help":

            print("\nHELP SUGGESTION")
            print("1. Choose a number between", lower_limit, "and", upper_limit)
            print("2. Think carefully before using your chance.")
            print("3. Follow the HIGHER and LOWER hints.")
            continue

        try:
            guess = int(guess)

        except ValueError:
            print("Please enter a valid number!")
            continue

        if guess < 1 or guess > 500:
            print("Enter a number between 1 and 500!")
            continue

        chances -= 1

        if guess == secret_number:

            won = True

            print("\n========================================")
            print("          CONGRATULATIONS!")
            print("========================================")
            print("You guessed the correct number!")
            print("Secret Number:", secret_number)
            print("Chances Used:", 6 - chances)
            print("Time Taken:", int(time.time() - start_time), "seconds")
            print("\nYOU DID IT! AMAZING JOB!")
            break

        elif guess < secret_number:

            lower_limit = max(lower_limit, guess + 1)

            print("\nYour guess is TOO LOW!")
            print("Suggestion: Try a HIGHER number.")
            print("Next possible range:", lower_limit, "to", upper_limit)

        else:

            upper_limit = min(upper_limit, guess - 1)

            print("\nYour guess is TOO HIGH!")
            print("Suggestion: Try a LOWER number.")
            print("Next possible range:", lower_limit, "to", upper_limit)

        print("Chances Left:", chances)

    if not won:

        print("\n========================================")
        print("             GAME OVER!")
        print("========================================")

        print("The correct number was:", secret_number)

        print("\nDon't feel bad!")
        print("You did your best!")
        print("Keep trying and never give up!")
        print("Better luck next time!")

    print("\nThank you for playing!")


guess_the_number()
